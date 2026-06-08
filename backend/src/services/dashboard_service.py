def build_dashboard(state):
    high = [s for s in state.ranked_signals if s.final_score >= 78]
    avg_engagement = round(sum(m["open_rate"] for m in state.engagement_metrics) / max(1, len(state.engagement_metrics)), 2)
    total_value = sum(v["estimated_value_usd"] for v in state.business_impact_scores.values())
    return {
        "run_id": state.run_id,
        "kpis": {
            "signals_discovered": len(state.raw_signals),
            "signals_researched": len(state.researched_signals),
            "high_impact_opportunities": len(high),
            "campaign_assets_generated": len(state.generated_assets),
            "approval_items": len(state.approval_items),
            "targeted_audiences": len([a for a, ids in state.audience_segments.items() if ids]),
            "estimated_business_value": total_value,
            "learning_gaps_detected": len([r for r in state.learning_recommendations if r["gap"] in ["High", "Medium"]]),
            "simulated_engagement_rate": avg_engagement,
        },
        "top_signals": [s.model_dump() for s in state.ranked_signals],
        "researched_signals": [r.model_dump() for r in state.researched_signals],
        "business_impact": state.business_impact_scores,
        "audience_segments": state.audience_segments,
        "content_strategy": state.content_strategy,
        "generated_assets": [a.model_dump() for a in state.generated_assets],
        "campaigns": state.generated_campaigns,
        "learning_recommendations": state.learning_recommendations,
        "publishing_plan": state.publishing_plan,
        "approval_items": state.approval_items,
        "publishing_actions": state.publishing_actions,
        "engagement_metrics": state.engagement_metrics,
        "optimization_recommendations": state.optimization_recommendations,
        "executive_report": state.executive_report,
        "agent_trace": [t.model_dump() for t in state.agent_trace],
        "errors": state.errors,
        "warnings": state.warnings,
    }
