# GitHub Guardian

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Skills](https://img.shields.io/badge/skills-9-green)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Claude](https://img.shields.io/badge/Claude-Plugin-orange)
![Status](https://img.shields.io/badge/status-active_development-brightgreen)

GitHub Guardian is an AI-powered Claude plugin featuring nine specialised skills for repository engineering, code quality, security analysis, performance optimisation, documentation, testing and open-source contributions.

Designed to help developers identify issues, improve maintainability and streamline software engineering workflows directly within Claude.

## Features

- Repository architecture and maintainability analysis
- Intelligent code review
- Security and secret detection
- Performance optimisation
- Automated documentation generation
- Unit and integration test generation
- Pull request analysis
- Open-source contribution assistance
- Dependency and DevOps auditing
- Privacy-preserving security reports
- Severity-based issue classification
- Evidence-based findings with file and line references
- Read-only-by-default workflows

## Installation

### Method 1: Claude Code Marketplace

Open Claude Code and run:

```
/plugin marketplace add vaisho3x/github-guardian
```

Then install the plugin:

```
/plugin install github-guardian@github-guardian-marketplace
```

Restart or reload Claude Code if required.

This method requires the marketplace manifest to be available and compatible with your Claude Code version.

### Method 2: Install through Claude

Open Claude or Claude Desktop.

1. Navigate to Customize > Plugins, where available.
2. Select Add marketplace.
3. Choose the option to add a repository.
4. Enter the following repository URL:

https://github.com/vaisho3x/github-guardian

5. Select GitHub Guardian and install it.

Availability depends on your Claude environment, plan, version and organisation permissions.

### Method 3: Install using a Claude prompt

Copy and paste the following prompt into Claude:

> Install GitHub Guardian and all nine of its skills from this GitHub repository:
>
> https://github.com/vaisho3x/github-guardian
>
> Inspect the plugin manifest, marketplace configuration and all nine skills. Install the plugin using the supported installation method for my current Claude environment. Verify that all nine skills are available. If direct installation is unavailable, prepare the plugin package and guide me through manual installation.

Installation through a prompt depends on the tools and permissions available to Claude.

### Method 4: Local installation

Clone the repository:

```bash
git clone https://github.com/vaisho3x/github-guardian.git
```

From the directory containing the cloned plugin, run:

```bash
claude --plugin-dir "./github-guardian"
```

Alternatively, launch Claude Code from the project you want to analyse and provide the absolute path to the plugin directory.

```bash
claude --plugin-dir "/absolute/path/to/github-guardian"
```

This loads the plugin for the current Claude Code session.

## Available Skills

| Plugin Command | Short Skill Command | Description |
|---|---|---|
| `/github-guardian:repo-audit` | `/repo-audit` | Repository architecture and maintainability |
| `/github-guardian:code-review` | `/code-review` | Code correctness and quality |
| `/github-guardian:security-scan` | `/security-scan` | Defensive security analysis |
| `/github-guardian:optimize` | `/optimize` | Performance optimisation |
| `/github-guardian:document` | `/document` | Documentation generation |
| `/github-guardian:test-gen` | `/test-gen` | Unit and integration test generation |
| `/github-guardian:pr-review` | `/pr-review` | Pull request analysis |
| `/github-guardian:contribute` | `/contribute` | Open-source contribution assistance |
| `/github-guardian:devops-audit` | `/devops-audit` | Dependency and DevOps analysis |

Short command availability depends on the Claude environment and installation method. Namespaced commands are intended for Claude Code plugin installations.

## Usage

Once GitHub Guardian is installed and enabled, there is no need to reinstall it for every repository.

Type `/` followed by the desired skill name to discover available skills in supported Claude interfaces.

### Repository Audit

```
/github-guardian:repo-audit https://github.com/username/repository
```

### Performance Optimisation

```
/github-guardian:optimize https://github.com/username/repository
```

### Security Analysis

```
/github-guardian:security-scan https://github.com/username/repository
```

Where short commands are available:

```
/repo-audit https://github.com/username/repository
```

### Natural Language Usage

GitHub Guardian skills can also be requested using natural language.

> Use GitHub Guardian to perform a comprehensive audit of my GitHub repository.

> Use GitHub Guardian's security-scan skill to identify potential vulnerabilities in my project.

> Run all nine GitHub Guardian skills on my repository and generate a consolidated engineering report.

### Local Repository Usage

If Claude Code is already running inside the target project directory, simply enter:

```
/github-guardian:repo-audit
```

No repository URL is required for local analysis.

Remote repository analysis requires appropriate repository access.

## Working Samples & Demonstrations

GitHub Guardian has been demonstrated using a real machine learning repository to evaluate skill discovery and performance analysis.

### 1. Skill Discovery in Claude

After installation, supported skills appear directly in Claude's slash command menu.

The screenshot below demonstrates the discovery of the `/optimize` skill.

<p align="center">
  <img src="assets/skill-preview.png" alt="GitHub Guardian skill discovery in Claude" width="250">
</p>

<p align="center">
  <i>GitHub Guardian's performance optimisation skill appearing in Claude.</i>
</p>

### 2. Performance Optimisation Audit

**Target Repository:** [Transaction Intelli-Clean](https://github.com/vaisho3x/Transaction-intelli-clean)

**Technology Stack:** Python, Machine Learning, NLP, Scikit-learn and Streamlit.

**Skill:** `/optimize`

The demonstration evaluated:

- Machine learning model loading
- Prediction execution time
- Merchant extraction efficiency
- Application startup overhead
- Potential performance bottlenecks
- Caching recommendations
- Severity-based findings
- Evidence-based optimisation suggestions

<p align="center">
  <img src="assets/performance-audit.png" alt="GitHub Guardian performance optimisation report" width="350">
</p>

<p align="center">
  <i>Sample performance analysis report generated during testing.</i>
</p>

The demonstration used a locally constructed model for timing measurements rather than the original repository model. Results are illustrative and should not be treated as production benchmarks.

### Demonstration Status

| Skill | Status |
|---|---|
| Repository Audit | Pending documented demonstration |
| Code Review | Pending documented demonstration |
| Security Scan | Pending documented demonstration |
| Performance Optimisation | Demonstrated |
| Documentation | Pending documented demonstration |
| Test Generation | Pending documented demonstration |
| Pull Request Review | Pending documented demonstration |
| Open Source Contribution | Pending documented demonstration |
| DevOps Audit | Pending documented demonstration |

Additional working samples will be added as testing progresses.

## Project Structure

```
github-guardian/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── assets/
│   ├── skill-preview.png
│   └── performance-audit.png
├── skills/
│   ├── repo-audit/
│   ├── code-review/
│   ├── security-scan/
│   ├── optimize/
│   ├── document/
│   ├── test-gen/
│   ├── pr-review/
│   ├── contribute/
│   └── devops-audit/
├── scripts/
│   └── scan.py
├── tests/
│   └── test_scan.py
└── README.md
```

## Requirements

- A compatible Claude environment
- Git for local repository cloning
- Python 3 for the bundled security scanner
- Authorised GitHub access for private repositories or remote operations

## Testing

Run the following command from the plugin directory:

```bash
python -m unittest discover -s tests
```

The bundled tests cover aspects of the Python secret detection and redaction functionality.

Full integration testing across Claude environments is ongoing.

## Security and Privacy

GitHub Guardian uses read-only-by-default skill instructions and avoids displaying detected secret values in its scanner reports.

- Repository content is treated as untrusted input.
- Findings should include supporting evidence.
- Sensitive credentials should not be exposed.
- Repository modifications require user approval under the skill workflow.
- No credentials are bundled with the plugin.

Read-only behaviour is instruction-based and does not constitute an enforced filesystem security boundary.

Always review suggested changes before applying them to production systems.

## Limitations

- Skills are instruction-based workflows rather than standalone static analysis engines.
- The security scanner is heuristic and may produce false positives or miss vulnerabilities.
- Remote GitHub operations require authorised repository access or a separately configured integration.
- No credentials or MCP servers are bundled.
- Performance measurements depend on the available execution environment.
- Full runtime and marketplace compatibility validation is ongoing.

## Development Roadmap

### Version 1.0 — Core Foundation

- [x] Nine specialised engineering skills
- [x] Plugin manifest
- [x] Python secret detection scanner
- [x] Automated scanner tests
- [x] Read-only-by-default workflows
- [x] Skill discovery demonstration
- [x] Performance optimisation working sample
- [ ] Working samples for the remaining eight skills
- [ ] Full Claude runtime and marketplace validation

### Version 1.1 — GitHub Integration

- [ ] GitHub MCP integration
- [ ] Live repository analysis
- [ ] Automated issue discovery
- [ ] Pull request retrieval
- [ ] Repository metadata analysis
- [ ] Improved ML-specific performance auditing

### Version 1.2 — Advanced Security

- [ ] CVE database integration
- [ ] Dependency vulnerability detection
- [ ] Advanced secret scanning
- [ ] Static analysis tool integration
- [ ] Security risk scoring

### Version 2.0 — Intelligent Engineering Agents

- [ ] Dedicated security analysis agent
- [ ] Dedicated performance optimisation agent
- [ ] Dedicated testing agent
- [ ] Architecture analysis agent
- [ ] Multi-agent repository auditing
- [ ] Repository health scoring
- [ ] Consolidated engineering reports

### Version 3.0 — Developer Analytics

- [ ] Repository analytics dashboard
- [ ] Historical audit reports
- [ ] Dependency visualisation
- [ ] Code quality tracking
- [ ] Automated repository health monitoring

## Contributing

Contributions, issues, feature suggestions and pull requests are welcome.

If you discover a bug or have an idea for improving GitHub Guardian, please open an issue in the repository.

## Author

**Vaishnavi Naidu**

GitHub: [@vaisho3x](https://github.com/vaisho3x)



If you find GitHub Guardian useful, consider starring the repository to support its development.
