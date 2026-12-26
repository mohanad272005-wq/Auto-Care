# AutoCare — Backend

Python + FastAPI server (planned). Will provide one REST API shared by the owner app
and the dealer portal.

## Planned
- Auth: sign up / sign in (bcrypt password hashing + JWT)
- Vehicles, maintenance records, reminders (PostgreSQL)
- AI engines: health index, symptom diagnosis
- Car-specialized assistant: LLM + RAG over maintenance references (pgvector), image understanding

## Run (once code is added)
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```
