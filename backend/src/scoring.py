def score_signal(signal: dict) -> dict:
    novelty = signal.get("novelty", 5)
    credibility = signal.get("credibility", 5)
    strategic_urgency = signal.get("urgency", 5)
    text = (signal.get("title", "") + " " + signal.get("text", "")).lower()
    business_impact = 9 if any(k in text for k in ["reduced", "faster", "won", "revenue", "%", "35", "42"]) else 6
    revenue_relevance = 9 if any(k in text for k in ["sales", "deal", "client", "manufacturing", "banking", "bfsi"]) else 5
    adoption_importance = 9 if any(k in text for k in ["learning", "completed", "governance", "delivery managers"]) else 6
    audience_breadth = min(10, 4 + len(signal.get("audience_hint", [])))
    reusability = 8 if any(k in text for k in ["framework", "accelerator", "platform", "agentic"]) else 6
    confidence = round((credibility + 7) / 2)
    final = (
        novelty * 0.12 + business_impact * 0.18 + revenue_relevance * 0.15 +
        adoption_importance * 0.14 + strategic_urgency * 0.15 + audience_breadth * 0.10 +
        reusability * 0.10 + confidence * 0.06
    ) * 10
    return {
        "business_impact": business_impact,
        "revenue_relevance": revenue_relevance,
        "adoption_importance": adoption_importance,
        "strategic_urgency": strategic_urgency,
        "audience_breadth": audience_breadth,
        "reusability": reusability,
        "confidence": confidence,
        "final_score": round(final, 1),
    }
