import json
from typing import Any, Dict, List
from src.config import settings

try:
    from openai import OpenAI
except Exception:
    OpenAI = None


def _enabled() -> bool:
    return bool(settings.enable_openai and settings.openai_api_key and OpenAI)


_client = None
if _enabled():
    _client = OpenAI(api_key=settings.openai_api_key, timeout=settings.openai_timeout_seconds)


def _extract_text(response: Any) -> str:
    text = getattr(response, "output_text", None)
    if text:
        return text
    try:
        chunks = []
        for item in response.output:
            for content in getattr(item, "content", []) or []:
                value = getattr(content, "text", None)
                if value:
                    chunks.append(value)
        return "\n".join(chunks)
    except Exception:
        return ""


def generate_text(system_prompt: str, user_prompt: str, fallback: str) -> str:
    if not _enabled() or _client is None:
        return fallback
    try:
        response = _client.responses.create(
            model=settings.openai_model,
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.25,
        )
        return _extract_text(response) or fallback
    except Exception as exc:
        return f"{fallback}\n\n[OpenAI fallback used: {type(exc).__name__}]"


def generate_json(system_prompt: str, user_prompt: str, fallback: Dict[str, Any]) -> Dict[str, Any]:
    if not _enabled() or _client is None:
        return fallback
    try:
        response = _client.responses.create(
            model=settings.openai_model,
            input=[
                {"role": "system", "content": system_prompt + "\nReturn only valid JSON."},
                {"role": "user", "content": user_prompt},
            ],
            text={"format": {"type": "json_object"}},
            temperature=0.15,
        )
        raw = _extract_text(response)
        return json.loads(raw) if raw else fallback
    except Exception:
        return fallback


# Backward-compatible aliases used by the original app.
def llm_json(system: str, user: str, fallback: dict) -> dict:
    return generate_json(system, user, fallback)


def llm_text(system: str, user: str, fallback: str) -> str:
    return generate_text(system, user, fallback)


def summarize_signal(signal: Dict[str, Any]) -> str:
    fallback = f"{signal.get('title', 'AI signal')}: {signal.get('text', '')}"
    return generate_text(
        "You summarize enterprise AI signals for business leaders.",
        json.dumps(signal, indent=2),
        fallback,
    )


def research_signal(signal: Dict[str, Any]) -> Dict[str, Any]:
    fallback = {
        "short_summary": f"{signal.get('title')}: {signal.get('text')}",
        "why_it_matters": "This signal may indicate a reusable AI adoption pattern or measurable business outcome.",
        "business_context": f"Relevant to {signal.get('business_unit', 'enterprise operations')} and AI transformation.",
        "related_enterprise_function": signal.get("business_unit", "Enterprise AI"),
        "ai_capability_type": "Agentic AI / Automation / Knowledge Intelligence",
        "adoption_opportunity": "Package this into a reusable playbook and target the roles most likely to benefit.",
        "risk_compliance_concern": "Validate data privacy, client confidentiality, and human approval before external publication.",
        "recommended_next_action": "Assign an owner, create role-specific messaging, and measure adoption over the next week.",
        "confidence_level": "medium",
    }
    return generate_json(
        "You are an enterprise AI research analyst. Enrich one internal AI signal into structured business intelligence.",
        "Return JSON with keys: short_summary, why_it_matters, business_context, related_enterprise_function, ai_capability_type, adoption_opportunity, risk_compliance_concern, recommended_next_action, confidence_level.\n\nSignal:\n" + json.dumps(signal, indent=2),
        fallback,
    )


def generate_campaign_asset(asset_type: str, audience: str, signals: List[Dict[str, Any]]) -> Dict[str, Any]:
    signal_titles = [s.get("title", s.get("short_summary", "AI signal")) for s in signals]
    fallback = {
        "subject_or_title": f"{asset_type}: AI adoption actions for {audience}",
        "body": (
            f"This {asset_type} highlights the most relevant enterprise AI signals for {audience}.\n\n"
            + "\n".join([f"- {title}" for title in signal_titles[:5]])
            + "\n\nRecommended action: review the highlighted signals, approve the draft, and launch a targeted adoption push this week."
        ),
        "key_messages": [
            "AI adoption is moving from experimentation to operating rhythm.",
            "The highest value signals are tied to measurable productivity, revenue, and reuse potential.",
            "Human approval is required before publishing externally.",
        ],
        "call_to_action": "Approve, personalize, and publish through the recommended channel.",
        "personalization_notes": f"Tune examples, metrics, and tone for {audience}.",
        "risk_notes": "Draft content. Verify confidentiality and source attribution before publication.",
    }
    return generate_json(
        "You create detailed enterprise-ready AI adoption campaign assets. Be specific, polished, and safe.",
        "Return JSON with keys: subject_or_title, body, key_messages, call_to_action, personalization_notes, risk_notes.\n"
        + f"Asset type: {asset_type}\nAudience: {audience}\nSignals:\n"
        + json.dumps(signals, indent=2),
        fallback,
    )


def generate_learning_path(role: str, gaps: Dict[str, Any], signals: List[Dict[str, Any]]) -> Dict[str, Any]:
    fallback = {
        "role": role,
        "path_title": f"{role} AI adoption sprint",
        "modules": ["Agentic AI fundamentals", "Responsible AI and governance", "Role-specific use cases", "Manager activation actions"],
        "duration": "2 weeks",
        "recommendation": f"Launch a targeted learning sprint for {role} based on the detected adoption gap.",
    }
    return generate_json(
        "You design practical role-based AI learning journeys for enterprise teams.",
        json.dumps({"role": role, "gaps": gaps, "signals": signals[:5]}, indent=2),
        fallback,
    )


def generate_executive_report(state: Dict[str, Any]) -> str:
    fallback = state.get("fallback_report", "AI Pulse OS completed the weekly enterprise AI intelligence run.")
    return generate_text(
        "You are an enterprise AI strategy officer writing for senior executives.",
        "Write a board-ready AI Pulse report from this JSON. Include decisions, value, risks, and next actions.\n" + json.dumps(state, indent=2, default=str)[:12000],
        fallback,
    )
