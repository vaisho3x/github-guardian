# GitHub Guardian

Nine read-only-by-default Claude Code skills for repository engineering.

## Local installation
Extract the ZIP and run `claude --plugin-dir /absolute/path/to/github-guardian` from the repository you want to inspect. Requires Claude Code. Python 3 is needed only for the bundled heuristic scanner.

## Commands
- `/github-guardian:repo-audit` — Audit repository architecture and maintainability
- `/github-guardian:code-review` — Review code for correctness and maintainability
- `/github-guardian:security-scan` — Review repository security defensively
- `/github-guardian:optimize` — Identify performance bottlenecks
- `/github-guardian:document` — Generate accurate repository documentation
- `/github-guardian:test-gen` — Design and generate regression and integration tests
- `/github-guardian:pr-review` — Review pull requests and prepare descriptions
- `/github-guardian:contribute` — Find and prepare open-source contributions
- `/github-guardian:devops-audit` — Review dependencies, CI/CD and deployment configuration

## Tests
Run `python -m unittest discover -s tests` from the plugin directory.

## Limitations
Skills are instruction-based workflows, not standalone static analysis engines. GitHub remote operations require a separately configured authorized GitHub integration or supplied data. No credentials or MCP server are bundled. Scanner is heuristic and may miss vulnerabilities or flag harmless examples. Claude runtime integration has not been tested.

## Publishing
Create a GitHub repository, upload this directory contents, choose a license, and document supported Claude versions after testing. No license has been selected on your behalf.
