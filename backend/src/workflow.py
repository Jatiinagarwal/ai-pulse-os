from uuid import uuid4
from src.models import WorkflowState
from src.database import save_run
from src.agents import (
    discovery_agent,
    research_agent,
    intelligence_agent,
    business_impact_agent,
    audience_agent,
    content_strategy_agent,
    campaign_agent,
    learning_agent,
    publishing_planner_agent,
    human_approval_agent,
    publishing_agent,
    analytics_agent,
    optimization_agent,
    executive_report_agent,
)

NODES = [
    ("enterprise_discovery_agent", discovery_agent.run),
    ("signal_research_agent", research_agent.run),
    ("signal_intelligence_agent", intelligence_agent.run),
    ("business_impact_agent", business_impact_agent.run),
    ("audience_segmentation_agent", audience_agent.run),
    ("content_strategy_agent", content_strategy_agent.run),
    ("campaign_generation_agent", campaign_agent.run),
    ("learning_recommendation_agent", learning_agent.run),
    ("publishing_planner_agent", publishing_planner_agent.run),
    ("human_approval_gate", human_approval_agent.run),
    ("publishing_agent", publishing_agent.run),
    ("engagement_analytics_agent", analytics_agent.run),
    ("optimization_agent", optimization_agent.run),
    ("executive_report_agent", executive_report_agent.run),
]


def run_workflow():
    state = WorkflowState(run_id=str(uuid4()))
    for name, fn in NODES:
        try:
            state = fn(state)
        except Exception as exc:
            state.errors.append(f"{name}: {type(exc).__name__}: {exc}")
            raise
    save_run(state)
    return state
