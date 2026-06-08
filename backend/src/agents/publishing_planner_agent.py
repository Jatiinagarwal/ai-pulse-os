from src.models import AgentTrace


def run(state):
    plan = []
    for asset in state.generated_assets:
        plan.append({
            "asset_id": asset.asset_id,
            "asset_type": asset.asset_type,
            "channel": asset.channel,
            "target_audience": asset.target_audience,
            "status": "waiting_for_approval",
            "destination": {
                "Outlook": "role-based email distribution list",
                "Teams": "targeted Teams channel",
                "SharePoint": "AI Adoption Portal",
                "LinkedIn": "company thought leadership draft queue",
            }.get(asset.channel, "internal portal"),
            "guardrail": "Human approval required before publishing; LinkedIn remains simulated unless OAuth is configured.",
        })
    state.publishing_plan = plan
    state.agent_trace.append(AgentTrace(agent="Publishing Planner Agent", message=f"Prepared {len(plan)} channel-specific publishing queue items without auto-publishing."))
    return state
