# AutoCare 🚗

**AI-powered vehicle maintenance platform** — graduation project, Nile University (Computer Science).

AutoCare connects a car owner with maintenance centers through one platform: the owner tracks the
car's health, describes a problem, gets an AI diagnosis and books a service; the workshop receives
the diagnosis report and logs the repair, which updates the owner's app automatically.

AutoCare is **hardware-optional** — it works fully without any device, and can optionally use an
OBD-II dongle for higher-precision live data. This is the project's main contribution.

---

## ✨ Features

**5 AI engines**
- Recommendation engine (parts, oil, comparisons)
- Symptom-based diagnosis engine
- Conversational AI assistant (RAG, car-specialized, understands images)
- Vehicle Health Index (0–100 score)
- Community intelligence & analytics

**Core & platform**
- Vehicle profile, maintenance history, smart reminders, smart dashboard
- Safety score + proactive accident-reduction alerts
- Multi vehicle types: passenger, light/heavy transport, motorcycles, fleet
- Two apps on one backend: Owner mobile app + Dealership desktop portal

---

## 📂 Project structure

```
AutoCare/
├── frontend/     # The UI (owner app + dealer portal)
├── backend/      # FastAPI server, AI engines, database (coming)
└── docs/         # Proposal, diagrams, datasets, presentation
```

- **frontend/** — currently a single-file React prototype (`autocare-react.html`).
  Open it directly in any browser (no build step needed).
- **backend/** — Python + FastAPI (planned): REST API, PostgreSQL + pgvector,
  the AI engines and the car-specialized assistant.

---

## 🛠 Tech stack

| Layer     | Technology                              |
|-----------|-----------------------------------------|
| Frontend  | React                                   |
| Backend   | Python · FastAPI                        |
| Database  | PostgreSQL (+ pgvector for RAG)         |
| AI        | ML (scikit-learn) + LLM API with RAG    |
| Security  | bcrypt (password hashing) · JWT         |

---

## 👥 Team

- Mohanad — (add GitHub handle)
- _teammate 2_
- _teammate 3_
- _teammate 4_
- _teammate 5_

---

## 🚀 Status

The UI prototype is complete and reviewed. The AI behind it is currently simulated;
the next phase connects the frontend to a real backend + AI (diagnosis model and RAG assistant).
