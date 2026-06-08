from datetime import datetime, timezone


def publish(subject: str, body: str, destination: str = "Leadership distribution list"):
    return {
        "channel": "Outlook",
        "destination": destination,
        "status": "simulated_published",
        "published_at": datetime.now(timezone.utc).isoformat(),
        "simulated_url": "https://outlook.example.local/drafts/ai-pulse-os",
        "message": f"Simulated Outlook email draft/publish for: {subject}",
        "preview": body[:180],
    }
