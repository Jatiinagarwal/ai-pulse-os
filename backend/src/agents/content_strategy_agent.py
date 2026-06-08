from src.models import AgentTrace


def run(state):
    top = state.ranked_signals[:5]
    strategy = {
        "narrative": "Move enterprise AI adoption from scattered experiments to measurable operating rhythm.",
        "primary_signals": [s.id for s in top],
        "audience_priority": ["executives", "sales", "delivery", "learning", "engineering", "marketing"],
        "channel_strategy": {
            "Executive Brief": "Outlook / leadership digest",
            "Sales Enablement Email": "Outlook to sales and account teams",
            "Delivery Team Update": "Teams delivery channel",
            "Internal Teams Post": "Teams AI adoption community",
            "LinkedIn Thought Leadership Draft": "External LinkedIn draft, approval required",
            "Internal Newsletter": "SharePoint AI adoption portal",
            "Learning Campaign Email": "Learning platform and Outlook",
            "Manager Action Memo": "Outlook to people managers",
        },
        "governance": "All assets remain needs_approval until a human approves them. External publishing is simulated only.",
    }
    state.content_strategy = strategy
    state.agent_trace.append(AgentTrace(agent="Content Strategy Agent", message="Created a channel-by-channel influence strategy and approval-safe publishing plan."))
    return state
