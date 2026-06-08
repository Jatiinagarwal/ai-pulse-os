import csv
from pathlib import Path
from src.models import AgentTrace
from src.openai_client import generate_learning_path

DATA = Path(__file__).resolve().parents[2] / "data" / "learning_records.csv"


def run(state):
    recs = []
    signal_payloads = [s.model_dump() for s in state.ranked_signals[:5]]
    with DATA.open() as f:
        for row in csv.DictReader(f):
            base = {
                "role": row["role"],
                "course": row["course"],
                "completion_rate": int(row["completion_rate"]),
                "gap": row["gap"],
                "recommendation": f"Launch a 45-minute guided sprint for {row['course']} targeting {row['role']}s.",
            }
            path = generate_learning_path(row["role"], base, signal_payloads)
            base.update({
                "path_title": path.get("path_title", f"{row['role']} AI adoption sprint"),
                "modules": path.get("modules", [row["course"]]),
                "duration": path.get("duration", "2 weeks"),
                "recommendation": path.get("recommendation", base["recommendation"]),
            })
            recs.append(base)
    state.learning_recommendations = recs
    state.agent_trace.append(AgentTrace(agent="Learning Recommendation Agent", message="Created role-based learning journeys from adoption gaps and current AI signals."))
    return state
