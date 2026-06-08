from src.models import AgentTrace


def run(state):
    # The workflow intentionally stops short of real publishing. The frontend endpoints approve/publish later.
    state.agent_trace.append(AgentTrace(agent="Human Approval Gate", message=f"Placed {len(state.approval_items)} generated assets into needs_approval status. No external content was auto-published."))
    return state
