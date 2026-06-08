from src.models import AgentTrace
AUDIENCES = ["executives","sales","delivery","engineering","learning","marketing"]
def run(state):
    mapping = {a: [] for a in AUDIENCES}
    for s in state.ranked_signals:
        for a in set(s.audience_hint):
            if a in mapping: mapping[a].append(s.id)
    state.audience_segments = mapping
    state.agent_trace.append(AgentTrace(agent="Audience Segmentation Agent", message="Mapped signals to executives, sales, delivery, engineering, learning, and marketing audiences."))
    return state
