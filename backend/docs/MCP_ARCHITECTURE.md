# MCP Architecture for AI Pulse OS

AI Pulse OS connectors are intentionally shaped so they can later be wrapped as MCP tools. The current project uses direct Python connector functions for reliability and local demo speed.

## Future MCP Tool Map

Discovery tools:

- `teams.search_messages(query, channels, since)`
- `sharepoint.search_pages(query, sites, since)`
- `github.search_repos(query, org, since)`
- `jira.search_issues(jql)`
- `learning.get_completion_records(course_ids, roles)`

Publishing tools:

- `outlook.create_draft(subject, body, recipients)`
- `teams.create_post(channel_id, body)`
- `sharepoint.create_page(site_id, title, body)`
- `linkedin.create_draft(company_id, body)`
- `learning.assign_course(course_id, audience)`

## Design Principle

Agents should depend on connector interfaces, not vendor SDKs directly. That lets the same agent call:

1. Mock connector during hackathon demos
2. REST/SDK connector in a pilot
3. MCP tool wrapper in a production agentic environment

## Example MCP Wrapper Shape

```python
@mcp.tool()
def teams_search_messages(query: str, channels: list[str], since: str) -> list[dict]:
    return teams_connector.search_messages(query=query, channels=channels, since=since)
```

## Governance

MCP tools that write content must support approval gates:

- `create_draft` is allowed after generation.
- `publish` requires a human-approved asset status.
- Every tool call should log `run_id`, `asset_id`, user identity, timestamp, and source signal IDs.
