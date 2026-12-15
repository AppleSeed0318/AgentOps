# AgentOps — AI Agent Reliability Platform

AgentOps is a local-first portfolio project for building, testing, evaluating, and monitoring AI agents. It demonstrates agent orchestration concepts, context management, policy constraints, evaluation suites, execution traces, and a feedback loop in a polished SaaS dashboard.

> **Honest demo note:** The default mode is a deterministic local simulation. It does not pretend to call an LLM or perform external actions. Add an OpenAI API key to enable real model-generated responses. Evaluation scores in this MVP are illustrative and are not a substitute for a production-grade evaluator or safety review.

## Product areas

- **Overview:** run volume, average score, pass rate, latency, platform health, and recent executions.
- **Agents:** create agents, select a model label, pause/activate agents, and launch test runs.
- **Evaluations:** run repeatable demo evaluation suites and view the latest score.
- **Runs:** search execution history and inspect inputs, outputs, traces, latency, and feedback.
- **Context:** product surface for connecting code, reviews, docs, and incident history.
- **Constraints:** example guardrails for secrets, tests, API compatibility, and destructive actions.
- **Feedback:** rate completed runs to record human feedback.

## Stack

- Frontend: React, Vite, Recharts, Lucide, custom responsive CSS
- Backend: Python, FastAPI, Pydantic
- Storage: SQLite (created automatically)
- Optional model: OpenAI Responses API
- Deployment: Docker Compose

## Run locally

### 1. Start the API

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
# Optional: copy .env.example to .env and set OPENAI_API_KEY
python run.py
```

API docs: http://127.0.0.1:8000/docs

### 2. Start the frontend

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173.

The frontend expects the API at `http://127.0.0.1:8000/api`. Override with `VITE_API_URL` if needed.

## Optional OpenAI model mode

Set these environment variables before starting the backend:

```bash
OPENAI_API_KEY=your_key_here
OPENAI_MODEL=gpt-4.1-mini
```

When the key is absent, AgentOps uses the built-in local demo simulator. When a key is present, the run endpoint calls the configured model. Keep API keys on the backend; never place them in frontend code or commit them to GitHub.

## Run with Docker Compose

```bash
# Optional model integration
export OPENAI_API_KEY=your_key_here
# On Windows PowerShell: $env:OPENAI_API_KEY="your_key_here"
docker compose up --build
```

Frontend: http://localhost:5173  
API: http://localhost:8000/docs

## API overview

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Health check |
| GET | `/api/overview` | Dashboard metrics |
| GET/POST | `/api/agents` | List/create agents |
| PATCH | `/api/agents/{id}` | Pause or activate an agent |
| GET/POST | `/api/runs` | List/create agent runs |
| GET | `/api/evaluations` | List evaluation suites |
| POST | `/api/evaluations/{id}/run` | Run an evaluation suite |
| POST | `/api/feedback` | Save human feedback |

## Repository layout

```text
agentops-platform/
├── backend/
│   ├── app/
│   │   ├── main.py          # API routes, SQLite models, demo orchestration
│   │   └── model.py         # Optional OpenAI adapter
│   ├── requirements.txt
│   ├── run.py
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── main.jsx         # React app and product interactions
│   │   └── style.css        # Responsive visual system
│   ├── package.json
│   └── Dockerfile
├── docs/
├── docker-compose.yml
└── README.md
```

## Current MVP boundaries and next steps

This is a functional portfolio MVP, not a production deployment platform. Context connectors currently have an interface placeholder; constraints are illustrative UI examples; the evaluation runner uses deterministic demo scoring. Before production use, implement authenticated workspaces, encrypted secrets, role-based access, durable migrations, queue-backed runs, real dataset versioning, model-specific evaluators, sandboxed tool execution, audit logs, and human approval workflows.

## Suggested portfolio demo

1. Create a new agent called `Release Risk Analyst`.
2. Run it with: `A release is ready, but the migration changes a public API. What should we check?`
3. Open the run trace and explain the context → constraints → response → gate flow.
4. Run the Grounding & Accuracy evaluation suite.
5. Rate the run to demonstrate the feedback capture path.

## License

MIT — see `LICENSE`.
