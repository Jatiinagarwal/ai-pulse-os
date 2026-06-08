import json
from pathlib import Path
from src.models import Signal, AgentTrace
from src.connectors import teams_connector, sharepoint_connector, github_connector, jira_connector, learning_connector

DATA = Path(__file__).resolve().parents[2] / "data" / "mock_signals.json"

def run(state):
    signals = []
    for key, conn in [("teams", teams_connector), ("sharepoint", sharepoint_connector), ("github", github_connector), ("jira", jira_connector), ("learning", learning_connector)]:
        signals.extend(conn.fetch(key))
    rows = json.loads(DATA.read_text())
    for r in rows:
        if r["source"] in ["Sales Wins", "Competitor News", "Innovation Portal"]:
            signals.append(Signal(**r))
    state.raw_signals = signals
    state.agent_trace.append(AgentTrace(agent="Enterprise Discovery Agent", message=f"Discovered {len(signals)} AI signals from mock MCP-style enterprise connectors."))
    return state
