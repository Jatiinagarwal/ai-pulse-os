# AI Pulse OS Real Integrations Roadmap

AI Pulse OS v2 keeps all external actions simulated by default. This protects demos and makes local execution reliable while preserving connector boundaries for real enterprise integrations.

## Microsoft Graph: Outlook, Teams, SharePoint

Use Microsoft Entra ID app registration with delegated or application permissions. Store credentials outside the frontend in backend environment variables or a secret manager.

Planned connector methods:

- `outlook.create_draft(subject, body, recipients)`
- `outlook.send_approved_message(message_id)`
- `teams.search_messages(query, channels, date_range)`
- `teams.create_post(channel_id, body)`
- `sharepoint.search_pages(query, site_id)`
- `sharepoint.create_page(site_id, title, body)`

Guardrails:

- Draft first, publish only after explicit approval.
- Log run ID, asset ID, source signal IDs, approver, and timestamp.
- Keep LinkedIn and external content approval-gated.

## GitHub API

Use GitHub App or PAT-based read-only access first.

Planned connector methods:

- `github.search_repos(query)`
- `github.search_code(query)`
- `github.list_recent_ai_projects(org)`
- `github.get_repo_activity(repo)`

## Jira API

Use OAuth or API token scoped to project search.

Planned connector methods:

- `jira.search_issues(jql)`
- `jira.get_issue(issue_key)`
- `jira.extract_ai_initiatives(projects)`

## LinkedIn API

Keep LinkedIn as draft-only until official API access, OAuth, and content governance are configured.

Planned connector methods:

- `linkedin.create_draft(company_id, body)`
- `linkedin.submit_for_review(draft_id)`
- `linkedin.publish_approved(draft_id)`

## Learning Platform

Connect to enterprise LMS APIs to retrieve course completion and assign role-based learning.

Planned connector methods:

- `learning.get_completion_rates(course_ids, role_filters)`
- `learning.assign_course(course_id, audience)`
- `learning.create_learning_path(role, modules)`

## Enterprise Search / Vector Database

Future enrichment should use enterprise search over approved knowledge sources, not arbitrary web browsing.

Options:

- SharePoint search index
- Microsoft Graph Search
- Azure AI Search
- pgvector/Postgres
- FAISS/Chroma for local demo mode

## Approval and Audit Workflows

Before real publishing:

- Add authenticated users.
- Add approver identity.
- Store approval timestamp.
- Add asset version history.
- Keep generated source signal lineage.
- Provide rollback and archive actions.
