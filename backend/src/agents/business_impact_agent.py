from src.models import AgentTrace

def run(state):
    state.business_impact_scores = {s.id: {"estimated_value_usd": int(s.final_score * 12500), "impact_level": "High" if s.final_score >= 78 else "Medium", "score": s.final_score} for s in state.ranked_signals}
    state.agent_trace.append(AgentTrace(agent="Business Impact Agent", message="Estimated quantified value and strategic impact for each signal."))
    return state
