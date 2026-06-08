from datetime import datetime, timezone
from src.models import Signal

SAMPLES = [
    {"id":"sharepoint-1","source":"SharePoint","title":"AI governance framework adopted","text":"New AI governance framework adopted by cloud delivery teams.","business_unit":"Governance","audience_hint":["executives","delivery","engineering"],"credibility":8,"urgency":7,"novelty":7}
]

def fetch(_key="sharepoint"):
    return [Signal(**x) for x in SAMPLES]


def publish_page(title: str, body: str, destination: str = "AI Adoption Portal"):
    return {
        "channel": "SharePoint",
        "destination": destination,
        "status": "simulated_published",
        "published_at": datetime.now(timezone.utc).isoformat(),
        "simulated_url": "https://sharepoint.example.local/sites/ai-pulse-os",
        "message": f"Simulated SharePoint page: {title}",
        "preview": body[:180],
    }
