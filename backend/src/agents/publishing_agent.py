from src.models import AgentTrace


def run(state):
    # Backward-compatible simulation for the dashboard, but no real external publish happens.
    state.publishing_actions = [
        {
            "channel": item["channel"],
            "target": item["destination"],
            "asset_id": item["asset_id"],
            "status": "queued_needs_approval",
            "message": "Generated and queued. Human approval required before publishing simulation.",
        }
        for item in state.publishing_plan
    ]
    state.agent_trace.append(AgentTrace(agent="Publishing Agent", message="Converted the publishing plan into an approval-safe publishing queue."))
    return state
