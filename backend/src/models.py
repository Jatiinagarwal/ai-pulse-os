from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class Signal(BaseModel):
    id: str
    source: str
    title: str
    text: str
    business_unit: str
    audience_hint: List[str] = Field(default_factory=list)
    credibility: int = Field(ge=1, le=10)
    urgency: int = Field(ge=1, le=10)
    novelty: int = Field(ge=1, le=10)


class ResearchedSignal(BaseModel):
    id: str
    source_signal_id: str
    title: str
    source: str
    short_summary: str
    why_it_matters: str
    business_context: str
    related_enterprise_function: str
    ai_capability_type: str
    adoption_opportunity: str
    risk_compliance_concern: str
    recommended_next_action: str
    confidence_level: str
    source_payload: Dict[str, Any] = Field(default_factory=dict)


class RankedSignal(Signal):
    business_impact: int
    revenue_relevance: int
    adoption_importance: int
    strategic_urgency: int
    audience_breadth: int
    reusability: int
    confidence: int
    final_score: float
    summary: str


class GeneratedAsset(BaseModel):
    asset_id: str
    asset_type: str
    target_audience: str
    subject_or_title: str
    body: str
    key_messages: List[str] = Field(default_factory=list)
    call_to_action: str
    personalization_notes: str
    source_signal_ids: List[str] = Field(default_factory=list)
    channel: str
    status: str = "needs_approval"
    risk_notes: str = "Draft content. Human approval required before publishing."


class AgentTrace(BaseModel):
    agent: str
    status: str = "completed"
    message: str
    details: Dict[str, Any] = Field(default_factory=dict)


class WorkflowState(BaseModel):
    run_id: str = ""
    raw_signals: List[Signal] = Field(default_factory=list)
    researched_signals: List[ResearchedSignal] = Field(default_factory=list)
    ranked_signals: List[RankedSignal] = Field(default_factory=list)
    business_impact_scores: Dict[str, Dict[str, Any]] = Field(default_factory=dict)
    audience_segments: Dict[str, List[str]] = Field(default_factory=dict)
    content_strategy: Dict[str, Any] = Field(default_factory=dict)
    generated_assets: List[GeneratedAsset] = Field(default_factory=list)
    generated_campaigns: Dict[str, str] = Field(default_factory=dict)  # backward-compatible dashboard shape
    learning_recommendations: List[Dict[str, Any]] = Field(default_factory=list)
    publishing_plan: List[Dict[str, Any]] = Field(default_factory=list)
    approval_items: List[Dict[str, Any]] = Field(default_factory=list)
    publishing_actions: List[Dict[str, Any]] = Field(default_factory=list)
    engagement_metrics: List[Dict[str, Any]] = Field(default_factory=list)
    optimization_recommendations: List[str] = Field(default_factory=list)
    executive_report: str = ""
    agent_trace: List[AgentTrace] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)
    warnings: List[str] = Field(default_factory=list)
