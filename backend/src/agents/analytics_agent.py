import csv, random
from pathlib import Path
from src.models import AgentTrace
DATA = Path(__file__).resolve().parents[2] / "data" / "engagement_seed.csv"

def run(state):
    random.seed(42)
    metrics = []
    with DATA.open() as f:
        for row in csv.DictReader(f):
            score_boost = min(0.15, sum([s.final_score for s in state.ranked_signals if row["audience"] in s.audience_hint]) / 5000)
            metrics.append({
                "audience": row["audience"],
                "open_rate": round(float(row["base_open_rate"]) + score_boost, 2),
                "click_rate": round(float(row["base_click_rate"]) + score_boost / 2, 2),
                "completion_rate": round(float(row["base_completion_rate"]) + score_boost / 3, 2),
                "shares": random.randint(8, 46),
                "adoption_signals": random.randint(3, 18)
            })
    state.engagement_metrics = metrics
    state.agent_trace.append(AgentTrace(agent="Engagement Analytics Agent", message="Simulated opens, clicks, completions, shares, and adoption signals."))
    return state
