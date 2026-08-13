# HungerSense AI

An AI-powered district hunger risk prediction system, built for **SDG 2: Zero Hunger** as part of the Lenovo AI Capstone Project.

HungerSense AI analyzes district-level food security indicators — food price trends, rainfall, crop condition, employment status, food stock availability, and community reports — to identify districts at risk of hunger and recommend action, before shortages become critical.

## Live links

| | Link |
|---|---|
| **Frontend (web app)** | [hunger-sense-frontend.vercel.app](https://hunger-sense-frontend.vercel.app) |
| **Backend (API)** | [hungersense-ai.onrender.com](https://hungersense-ai.onrender.com) |


> Note: the backend runs on Render's free tier, which sleeps after inactivity. The first request after a period of inactivity may take 30–60 seconds while the service wakes up.

## How it works

1. **Data source** — District-level indicators are collected in a Google Sheet ("Zero Hunger").
2. **AI risk analysis** — An n8n workflow reads each district's row and passes it to an LLM (Groq's `llama-3.1-8b-instant`, via LangChain/LangGraph) with a structured prompt. The model returns a Hunger Risk Score (0–100), a Risk Level (Low/Medium/High/Critical), the main contributing reason, and a recommended action.
3. **Results written back** — The computed risk data is written back into the Google Sheet, exported as `hunger_data.csv` for the API to serve.
4. **Alerting** — If any district's risk score is ≥70, the workflow automatically generates a formatted HTML report and emails it to the relevant contact.
5. **Serving** — A FastAPI backend (`app.py`) loads `hunger_data.csv` and exposes a `/district/{district_name}` endpoint that returns the precomputed risk assessment instantly.
6. **Frontend** — A simple web page lets users type a district name and see its risk assessment.

## Repositories

### Frontend — [HungerSense-Frontend](https://github.com/Priya1810221/HungerSense-Frontend)

Plain HTML, CSS, and JavaScript. Calls the backend's `/district/{district_name}` endpoint and renders the result.

```
├── index.html      # Page structure and input form
├── style.css       # Styling
└── script.js       # Fetches risk data from the backend and renders results
```

**Run locally:** open `index.html` directly in a browser — no build step needed. It calls the live backend, so no local backend setup is required to test it.

### Backend — [HungerSense-AI](https://github.com/Priya1810221/HungerSense-AI)

FastAPI service that serves precomputed risk data.

**API:**
- `GET /` — health check
- `GET /district/{district_name}` — returns risk assessment for a district, e.g.:
```json
{
  "district": "Raigarh",
  "risk_level": "Critical",
  "risk_score": 85,
  "families_needing_assistance": 180,
  "reason": "...",
  "recommended_action": "..."
}
```

**Run locally:**
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```
API available at `http://localhost:8000`.

## Tech stack

- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Backend:** Python, FastAPI, Uvicorn, Pandas
- **AI / LLM:** Groq (`llama-3.1-8b-instant`), LangChain, LangGraph
- **Automation:** n8n (data retrieval, AI analysis, results write-back, alerting)
- **Data storage:** Google Sheets, exported to CSV
- **Alerting:** Gmail (via n8n)
- **Deployment:** Render (backend), Vercel (frontend)

## Future scope

- Live, on-demand AI analysis per district instead of scheduled batch updates
- Expanded district coverage
- Real-time data integration (weather, market price, employment APIs)
- Interactive risk map across all districts
- Mobile app for field workers and NGO staff
- Historical trend tracking per district
