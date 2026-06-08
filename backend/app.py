import traceback

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.config import get_cors_origins
from src.database import (
    get_agent_trace,
    get_asset,
    get_run,
    init_db,
    list_assets,
    list_publishing_queue,
    list_runs,
    save_publishing_action,
    update_asset_status,
)
from src.services.dashboard_service import build_dashboard
from src.workflow import run_workflow


app = FastAPI(title="AI Pulse OS API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

LAST_RESULT = None


@app.on_event("startup")
def startup():
    init_db()


@app.get("/")
def root():
    return {
        "app": "AI Pulse OS",
        "status": "running",
        "health": "/health",
        "docs": "/docs",
        "run_pulse": "/api/run-weekly-pulse",
    }


@app.get("/health")
def health():
    return {"status": "ok", "service": "AI Pulse OS"}


def execute_weekly_pulse():
    global LAST_RESULT

    try:
        state = run_workflow()
        LAST_RESULT = build_dashboard(state)
        return LAST_RESULT

    except Exception as exc:
        traceback.print_exc()
        return JSONResponse(
            status_code=500,
            content={
                "error": "AI Pulse workflow failed",
                "detail": str(exc),
                "type": type(exc).__name__,
            },
        )


@app.post("/api/run-weekly-pulse")
def run_weekly_pulse_post():
    return execute_weekly_pulse()


@app.get("/api/run-weekly-pulse")
def run_weekly_pulse_get():
    return execute_weekly_pulse()


@app.get("/api/latest")
def latest():
    return LAST_RESULT or {"message": "No run yet. Click Run Weekly AI Pulse."}


@app.get("/api/runs")
def runs():
    return list_runs()


@app.get("/api/runs/{run_id}")
def run_detail(run_id: str):
    run = get_run(run_id)
    if not run:
        return JSONResponse(status_code=404, content={"error": "Run not found"})
    return run


@app.get("/api/assets")
def assets():
    return list_assets()


@app.get("/api/assets/{asset_id}")
def asset_detail(asset_id: str):
    asset = get_asset(asset_id)
    if not asset:
        return JSONResponse(status_code=404, content={"error": "Asset not found"})
    return asset


@app.post("/api/assets/{asset_id}/approve")
def approve_asset(asset_id: str):
    asset = update_asset_status(asset_id, "approved")
    if not asset:
        return JSONResponse(status_code=404, content={"error": "Asset not found"})
    return asset


@app.post("/api/assets/{asset_id}/publish")
def publish_asset(asset_id: str):
    asset = get_asset(asset_id)

    if not asset:
        return JSONResponse(status_code=404, content={"error": "Asset not found"})

    if asset.get("status") != "approved":
        return JSONResponse(
            status_code=400,
            content={"error": "Asset must be approved before publishing"},
        )

    updated_asset = update_asset_status(asset_id, "published")

    action = {
        "asset_id": asset_id,
        "run_id": updated_asset.get("run_id", "manual"),
        "channel": updated_asset.get("channel", "simulated"),
        "status": "published",
        "message": "Simulated publish completed. No real external channel was modified.",
        "simulated_url": f"https://internal.example.com/ai-pulse/assets/{asset_id}",
    }

    save_publishing_action(
        updated_asset.get("run_id", "manual"),
        asset_id,
        action,
    )

    return {
        "asset": updated_asset,
        "publishing_action": action,
    }


@app.get("/api/publishing-queue")
def publishing_queue():
    return list_publishing_queue()


@app.get("/api/agent-trace/{run_id}")
def agent_trace(run_id: str):
    return get_agent_trace(run_id)