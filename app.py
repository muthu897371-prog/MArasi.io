from pathlib import Path
import os,re,requests
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BASE=Path(__file__).resolve().parent.parent
KB=BASE/"knowledge_base"
OLLAMA_URL=os.getenv("OLLAMA_URL","http://127.0.0.1:11434")
MODEL=os.getenv("OLLAMA_MODEL","llama3.2:3b")

app=FastAPI(title="AI Assist Local API")
app.add_middleware(CORSMiddleware,allow_origins=["*"],allow_credentials=True,allow_methods=["*"],allow_headers=["*"])

class ChatRequest(BaseModel):
    message:str
    speak:bool=True

def load_documents():
    return [(p.name,p.read_text(encoding="utf-8",errors="ignore")) for p in KB.glob("*.txt")]

def retrieve(query,limit=4):
    terms=set(re.findall(r"[a-zA-Z0-9\u0B80-\u0BFF]+",query.lower()))
    scored=[]
    for name,text in load_documents():
        score=sum(text.lower().count(t) for t in terms if len(t)>2)
        if score: scored.append((score,name,text))
    scored.sort(reverse=True)
    return scored[:limit]

def ask_ollama(question,context):
    prompt="""You are AI Assist, a college student assistant.
Answer using ONLY the trusted local context below. Never invent college-specific
dates, fees, rules, phone numbers, or notices. If context is insufficient, say
verified information was not found and advise contacting the relevant department.
Understand English, Tamil, and Tanglish and reply in the user's language when practical.
Keep answers concise.

TRUSTED LOCAL CONTEXT:
%s

STUDENT QUESTION:
%s
"""%(context or "No matching local information was found.",question)
    r=requests.post(f"{OLLAMA_URL}/api/generate",json={"model":MODEL,"prompt":prompt,"stream":False},timeout=90)
    r.raise_for_status()
    return r.json().get("response","").strip()

@app.get("/health")
def health():
    ollama=False
    try: ollama=requests.get(f"{OLLAMA_URL}/api/tags",timeout=3).ok
    except requests.RequestException: pass
    return {"ok":True,"ollama":ollama,"model":MODEL}

@app.post("/chat")
def chat(req:ChatRequest):
    hits=retrieve(req.message)
    context="\n\n".join(f"[{n}]\n{t}" for _,n,t in hits)
    try: answer=ask_ollama(req.message,context)
    except Exception: answer="I couldn't reach the local AI model. Please start Ollama and try again."
    language="ta" if re.search(r"[\u0B80-\u0BFF]",req.message) else "en"
    return {"answer":answer,"language":language,"speak":req.speak}
