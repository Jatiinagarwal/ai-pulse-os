from src.models import RankedSignal, AgentTrace
from src.scoring import score_signal

def run(state):
    ranked = []
    for s in state.raw_signals:
        scores = score_signal(s.model_dump())
        ranked.append(RankedSignal(**s.model_dump(), **scores, summary=f"{s.title}: {s.text}"))
    state.ranked_signals = sorted(ranked, key=lambda x: x.final_score, reverse=True)
    state.agent_trace.append(AgentTrace(agent="Signal Intelligence Agent", message="Ranked signals by novelty, credibility, urgency, breadth, and reuse potential."))
    return state
