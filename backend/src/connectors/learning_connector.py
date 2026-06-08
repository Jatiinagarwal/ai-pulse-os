from datetime import datetime, timezone
from src.models import Signal

SAMPLES = [
    {"id":"learning-1","source":"Learning Platform","title":"Agentic AI fundamentals completion gap","text":"Only 18% of delivery managers completed Agentic AI fundamentals.","business_unit":"Learning","audience_hint":["executives","delivery","learning"],"credibility":9,"urgency":9,"novelty":6}
]

def fetch(_key="learning"):
    return [Signal(**x) for x in SAMPLES]


def assign_course(course: str, audience: str):
    return {
        "channel": "Learning Platform",
        "destination": audience,
        "status": "simulated_assignment_created",
        "published_at": datetime.now(timezone.utc).isoformat(),
        "simulated_url": "https://learning.example.local/assignments/ai-pulse-os",
        "message": f"Simulated course assignment: {course} for {audience}",
    }
