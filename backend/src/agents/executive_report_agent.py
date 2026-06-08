from src.models import AgentTrace
from src.openai_client import generate_executive_report


def run(state):
    total_value = sum(v["estimated_value_usd"] for v in state.business_impact_scores.values())
    high = [s for s in state.ranked_signals if s.final_score >= 78]
    top = state.ranked_signals[:3]
    fallback = f"""# Executive AI Pulse Report

AI Pulse OS discovered {len(state.raw_signals)} enterprise AI signals, enriched {len(state.researched_signals)} with research context, and ranked {len(high)} as high-impact opportunities. Estimated influenced business value is ${total_value:,.0f}.

## Top Signals
""" + "\n".join([f"- {s.title}: score {s.final_score}, audience {', '.join(s.audience_hint)}" for s in top]) + f"""

## Decision
Approve the highest priority campaign assets, publish the internal assets first, and keep external LinkedIn content in draft until human review is complete.

## Governance
All generated assets are in needs_approval status. The system simulates publishing and keeps audit logs for source signals and agent decisions.
"""
    state.executive_report = generate_executive_report({
        "fallback_report": fallback,
        "run_id": state.run_id,
        "kpis": {
            "signals": len(state.raw_signals),
            "researched": len(state.researched_signals),
            "assets": len(state.generated_assets),
            "estimated_value_usd": total_value,
        },
        "top_signals": [s.model_dump() for s in top],
        "approval_items": state.approval_items,
        "risks": state.warnings,
    })
    state.agent_trace.append(AgentTrace(agent="Executive Report Agent", message="Prepared a board-ready report with decisions, value, risks, and approval-safe next actions."))
    return state
