# AI Assist — Offline-First Student Assistant

Hackathon-ready voice + text student assistant. GitHub Pages hosts the static
frontend; Python/FastAPI + Ollama run locally for offline AI.

## Requirements
- Python 3.10+
- Ollama: https://ollama.com/
- Chrome or Edge recommended for voice recognition

## Install local AI
Install Ollama, then:
```bash
ollama pull llama3.2:3b
```

## Install backend
```bash
python -m venv .venv
```
Windows:
```bash
.venv\Scripts\activate
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Then:
```bash
pip install -r backend/requirements.txt
```

## Start backend
```bash
uvicorn backend.app:app --reload --port 8000
```

## Run frontend locally
```bash
python -m http.server 5500
```
Open http://127.0.0.1:5500

## Add college knowledge
Put verified `.txt` files into `knowledge_base/`.
Suggested files: fees.txt, library.txt, hostel.txt, transport.txt,
departments.txt, examination_rules.txt, academic_calendar.txt and notices.txt.

## GitHub Pages
Upload the repository and enable Settings → Pages → Deploy from branch.
GitHub Pages can host the static frontend, but it cannot run Python or Ollama.
For a fully public multi-user deployment, host the backend separately.
For an offline demo, run frontend and backend locally.

## Important
Do not commit passwords, API keys, private student records, or confidential
documents. Replace all sample knowledge with official college information.
