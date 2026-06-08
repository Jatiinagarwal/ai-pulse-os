from uuid import uuid4
from src.models import AgentTrace, ResearchedSignal
from src.openai_client import research_signal


def run(state):
    researched = []
    for signal in state.raw_signals:
        enriched = research_signal(signal.model_dump())
        researched.append(
            ResearchedSignal(
                id=f"research-{uuid4().hex[:10]}",
                source_signal_id=signal.id,
                title=signal.title,
                source=signal.source,
                short_summary=enriched.get("short_summary", signal.text),
                why_it_matters=enriched.get("why_it_matters", "This AI signal may be strategically relevant."),
                business_context=enriched.get("business_context", signal.business_unit),
                related_enterprise_function=enriched.get("related_enterprise_function", signal.business_unit),
                ai_capability_type=enriched.get("ai_capability_type", "Enterprise AI"),
                adoption_opportunity=enriched.get("adoption_opportunity", "Create targeted adoption action."),
                risk_compliance_concern=enriched.get("risk_compliance_concern", "Review confidentiality and governance."),
                recommended_next_action=enriched.get("recommended_next_action", "Assign an owner and track adoption."),
                confidence_level=enriched.get("confidence_level", "medium"),
                source_payload=signal.model_dump(),
            )
        )
    state.researched_signals = researched
    state.agent_trace.append(
        AgentTrace(
            agent="Signal Research Agent",
            message=f"Enriched {len(researched)} signals with business context, adoption opportunity, risk notes, and next action.",
        )
    )
    return state
