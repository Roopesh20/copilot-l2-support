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
