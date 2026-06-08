# AI Pulse OS v2

AI Pulse OS is an autonomous enterprise AI intelligence and influence engine. It discovers AI signals, researches why they matter, scores business impact, creates role-specific content assets, queues human approval, simulates publishing, measures engagement, and recommends next actions.

This is not a newsletter generator. It is a demo-ready operating loop for enterprise AI adoption.

## What changed in v2

- Real OpenAI API integration path with fallback mode
- Signal Research Agent
- Content Strategy Agent
- Detailed channel-specific generated assets
- Approval queue and publishing queue
- Approve and simulated publish endpoints
- Better SQLite persistence
- React assets workspace
- Real integration and MCP architecture docs

## Run backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
uvicorn app:app --reload --port 8000
```

macOS/Linux:

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app:app --reload --port 8000
```

Open:

- Backend health: `http://127.0.0.1:8000/health`
- API docs: `http://127.0.0.1:8000/docs`

## Run frontend

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## Enable OpenAI

Edit `backend/.env`:

```env
OPENAI_API_KEY=your_api_key_here
OPENAI_MODEL=gpt-4.1-mini
ENABLE_OPENAI=true
OPENAI_TIMEOUT_SECONDS=45
```

If no key is present, the app still runs with deterministic fallback content.

## Main endpoints

- `POST /api/run-weekly-pulse`
- `GET /api/latest`
- `GET /api/runs`
- `GET /api/runs/{run_id}`
- `GET /api/assets`
- `GET /api/assets/{asset_id}`
- `POST /api/assets/{asset_id}/approve`
- `POST /api/assets/{asset_id}/publish`
- `GET /api/publishing-queue`
- `GET /api/agent-trace/{run_id}`

## Demo flow

1. Open the frontend.
2. Click **Run Weekly AI Pulse**.
3. Show the agent trace.
4. Show researched signals and impact scoring.
5. Open Generated Assets Workspace.
6. Approve one asset.
7. Publish it in simulation.
8. Show publishing queue and executive report.

## Safety

- Generated content starts as `needs_approval`.
- Publishing is simulated.
- LinkedIn remains draft-only.
- Source signal IDs are kept on every asset.
- API keys stay backend-only.
