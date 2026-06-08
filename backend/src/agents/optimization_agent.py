from src.models import AgentTrace

def run(state):
    top = state.ranked_signals[0]
    lowest_learning = min(state.learning_recommendations, key=lambda r: r["completion_rate"])
    state.optimization_recommendations = [
        f"Amplify '{top.title}' across executive and sales channels because it has the highest impact score ({top.final_score}).",
        f"Trigger manager nudges for {lowest_learning['role']}s; completion is only {lowest_learning['completion_rate']}%.",
        "Suppress generic newsletters; personalize each message by role and next action.",
        "Create a follow-up sales battlecard from the AI modernization deal win.",
        "Ask delivery leaders to nominate two reusable accelerators for next week's pulse."
    ]
    state.agent_trace.append(AgentTrace(agent="Optimization Agent", message="Recommended what to amplify, personalize, suppress, and follow up next week."))
    return state
