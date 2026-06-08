import json
from pathlib import Path
from src.models import Signal

DATA = Path(__file__).resolve().parents[2] / "data" / "mock_signals.json"
SOURCE_MAP = {
    "teams": "Teams", "sharepoint": "SharePoint", "github": "GitHub", "jira": "Jira", "learning": "Learning Platform"
}

def fetch(source_key: str):
    rows = json.loads(DATA.read_text())
    wanted = SOURCE_MAP[source_key]
    return [Signal(**r) for r in rows if r["source"] == wanted]
