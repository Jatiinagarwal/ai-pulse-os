# AI Pulse OS Architecture and Implementation Plan

## Product concept

AI Pulse OS is an autonomous enterprise intelligence and influence engine. It finds AI adoption signals, scores them, estimates business impact, decides target audiences, generates role-specific campaigns, recommends learning journeys, simulates publishing, measures engagement, and recommends next actions.

## Why this wins

The demo tells a stronger story than content generation. It shows an operating loop:

- What matters?
- Who should know?
- What action should happen?
- How do we measure adoption?
- What should improve next week?

## System design

React UI → FastAPI API → Agent workflow → SQLite + mock connectors → dashboard response.

## MCP design

The current MVP uses mock MCP-style connector modules. Each connector exposes a small tool-like function such as `fetch()` or `publish()`. In production, these become MCP tools/servers for Teams, SharePoint, GitHub, Jira, Outlook, LinkedIn, LMS, CRM, and analytics.

## Database schema

- agent_runs
- signals
- ranked_signals
- campaign_assets
- learning_recommendations
- publishing_actions
- engagement_metrics
- optimization_recommendations

## Implementation order

1. Mock data and connectors
2. Pydantic workflow state
3. Scoring and agent files
4. FastAPI endpoints
5. SQLite persistence
6. React executive dashboard
7. Demo script and pitch
