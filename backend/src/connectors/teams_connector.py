from datetime import datetime, timezone
from src.models import Signal

SAMPLES = [
    {"id":"teams-1","source":"Teams","title":"GenAI code migration accelerator","text":"GenAI code migration accelerator reduced legacy modernization effort by 35% for a banking client.","business_unit":"Delivery","audience_hint":["executives","sales","delivery","engineering"],"credibility":9,"urgency":8,"novelty":8}
]

def fetch(_key="teams"):
    return [Signal(**x) for x in SAMPLES]


def publish_post(title: str, body: str, destination: str = "AI Adoption Teams channel"):
    return {
        "channel": "Teams",
        "destination": destination,
        "status": "simulated_published",
        "published_at": datetime.now(timezone.utc).isoformat(),
        "simulated_url": "https://teams.example.local/channel/ai-adoption",
        "message": f"Simulated Teams post: {title}",
        "preview": body[:180],
    }
