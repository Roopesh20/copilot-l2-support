# L2 support Copilot assistant

New recommended entry point: `l2.py`. Python 3.10+; no third-party packages. This is a generic starter, not an employer-authorized integration. This personal private repository must only be cloned to an employer-managed device if the employer explicitly permits it. Otherwise use an approved enterprise repository and approved transfer process; do not bypass controls or upload company code, ticket records, logs or credentials to this repository.

## Quick start (macOS Terminal)

```bash
git --version
python3 --version
gh auth status
# Only if authorized to access this personal repository:
gh repo clone Roopesh20/copilot-l2-support
cd copilot-l2-support
python3 l2.py doctor
python3 l2.py self-test
python3 l2.py demo incident
python3 l2.py checklist
```

If the repository is already cloned, use `git pull --ff-only` from its folder. If GitHub CLI is unavailable, use an approved Git client with the repository HTTPS URL. Git access does not imply a Copilot license, personal repository access or approval for work data.

## Daily use

```bash
python3 l2.py prompt incident
python3 l2.py prompt splunk
python3 l2.py prompt dynatrace
python3 l2.py prompt sql
python3 l2.py prompt pipeline
python3 l2.py prompt application
python3 l2.py prompt defect
python3 l2.py prompt handoff
python3 l2.py prompt daily
```

Each command asks seven short questions and prints a task-specific prompt. Leave unknown fields blank. Use synthetic or generic sanitized facts only; never enter PHI, real identifiers, raw logs, company code or secrets. Review the resulting prompt, then paste it into your approved enterprise Copilot Chat in VS Code (Ask/read-only mode). The default mode makes no network calls, reads no code or logs, and saves nothing.

If IT has approved native Copilot CLI, the correct enterprise account and configuration, and the complete prompt is permitted, you may add `--copilot` to a demo or prompt command. The script displays the prompt and requires explicit confirmations before invoking the existing CLI helper. CLI permissions are not a security sandbox; no extra MCP servers or plugins. Never use a personal AI account for work data. The CLI integration is not tested against your organization's environment. If it fails, use the local preview and approved Copilot Chat instead.

The assistant does not connect to ServiceNow, Rally, Splunk, Dynatrace, SQL Server, Azure SQL or pipeline APIs. It drafts investigation steps, query templates and updates for your review, not actual results. Run diagnostics manually in the approved tools, with read-only access and human review. Never run a generated query or change production blindly. No automatic incident closure, deployment, restart, ticket edits or scheduled production tasks.

## Legacy developer/Jira commands

The following older workflow is retained for compatibility, not required for the new L2 commands. Do not use its Jira, repository-scanning or PR functions with employer resources unless explicitly authorized. The legacy workflow has different data handling and may fetch source code or ticket content; prefer the local-only L2 workflow.

# Jira Copilot developer tools — independent starter
Requires Python 3.10+, Git, GitHub CLI and native Copilot CLI approved by your employer. No pip dependencies. Do not transfer old employer source or credentials. Only use approved repositories and AI services; inspect prompts for confidential data, credentials and PHI before sending. This tool uses Jira Cloud REST v3 email/token authentication; enterprise SSO or Data Center may require changes. Install through IT if missing. Use `gh auth login` (approved host/account), launch `copilot` and use `/login` if requested. Check `copilot --help` for the permission flags used. Do not bypass enterprise restrictions. From PowerShell in this folder:

```
python devtools.py doctor
python devtools.py setup
python devtools.py analyze PROJ-123
python devtools.py branch PROJ-123
```
Review and edit suggestions in your IDE. Stage only intended files and commit using your IDE or Git. Run tests per repository. Then `python devtools.py pr PROJ-123` to preview a summary and optionally push and create a draft PR. No automatic merge or code edits. Search is keyword-based over tracked files in approved local repositories; context is limited and may miss relevant files. Reports may contain sensitive data; keep local under approved storage. Copilot prompts are displayed before transmission; filename filtering is not a complete secret or PHI scanner. Live integrations and Windows have not been tested here. Native Copilot executable required; npm .cmd wrappers are intentionally not executed by this starter.

## L2 incident support
Use the employer-approved enterprise Copilot only. Never submit PHI, member/patient identifiers, credentials, raw production records or restricted logs. Redact locally before use; this tool does not guarantee redaction. Do not run generated SQL without review and approved read-only access. No database connection, automatic incident updates or production remediation is included.

Run `python incident.py INC-123 --manual --preview-only` for a local dry run without Jira or Copilot. Enter sanitized notes when prompted. To use Jira Cloud with approved credentials, use `python incident.py PROJ-123`. For a pre-redacted log file add `--log path/to/redacted.txt`. Omit `--preview-only` to request Copilot analysis after reviewing the prompt and confirming. Configure approved local clones with `python devtools.py setup`. The existing development commands remain available. Jira Data Center, ServiceNow and other internal systems require separate approved integration. CLI permission flags are not a sandbox; use an IT-approved configuration without extra MCP servers or plugins. Reports may contain confidential information; keep them in approved storage and follow retention rules.
