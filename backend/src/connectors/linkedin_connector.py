from datetime import datetime, timezone


def publish(body: str, destination: str = "Company LinkedIn draft queue"):
    return {
        "channel": "LinkedIn",
        "destination": destination,
        "status": "simulated_draft_created",
        "published_at": datetime.now(timezone.utc).isoformat(),
        "simulated_url": "https://linkedin.example.local/company/drafts/ai-pulse-os",
        "message": "Simulated LinkedIn draft only. External publishing requires human approval and OAuth configuration.",
        "preview": body[:180],
    }
