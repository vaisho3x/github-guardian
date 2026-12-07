# GitHub Guardian

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Skills](https://img.shields.io/badge/skills-9-green)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Claude](https://img.shields.io/badge/Claude-Plugin-orange)

GitHub Guardian is an AI-powered Claude plugin featuring nine specialised skills for repository engineering, code quality, security analysis, performance optimisation, documentation, testing and open-source contributions.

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

### Method 2: Install through Claude

Open Claude or Claude Desktop.

1. Navigate to Customize > Plugins.
2. Select Add marketplace.
3. Choose Add from a repository.
4. Enter the following repository URL:

https://github.com/vaisho3x/github-guardian

5. Select GitHub Guardian and install it.

Availability depends on your Claude plan, version
and organisation permissions.

### Method 3: Install using a Claude prompt

Copy and paste the following prompt into Claude
Code or Cowork:

> Install GitHub Guardian from
> https://github.com/vaisho3x/github-guardian
>
> Inspect the plugin manifest, marketplace
> configuration and all nine skills. Install
> the plugin using the supported installation
> method for my current Claude environment.
> Verify that all nine skills are available.
> If direct installation is unavailable,
> prepare the plugin package and guide me
> through manual installation.

Installation through a prompt depends on the
tools and permissions available to Claude.

### Method 4: Local installation

Clone the repository:

```bash
git clone https://github.com/vaisho3x/github-guardian.git
```

From the directory containing the cloned plugin:

```bash
claude --plugin-dir "./github-guardian"
```

Alternatively, provide the absolute path to
the plugin directory while launching Claude Code
from the project you want to analyse.

## Available Skills

| Plugin Command | Standalone Skill Command | Description |
|---|---|---|
| `/github-guardian:repo-audit` | `/repo-audit` | Repository architecture and maintainability |
| `/github-guardian:code-review` | `/code-review` | Code correctness and quality |
| `/github-guardian:security-scan` | `/security-scan` | Defensive security analysis |
| `/github-guardian:optimize` | `/optimize` | Performance optimization |
| `/github-guardian:document` | `/document` | Documentation generation |
| `/github-guardian:test-gen` | `/test-gen` | Unit and integration test generation |
| `/github-guardian:pr-review` | `/pr-review` | Pull request analysis |
| `/github-guardian:contribute` | `/contribute` | Open-source contribution assistance |
| `/github-guardian:devops-audit` | `/devops-audit` | Dependency and DevOps analysis |
## Requirements

- A compatible Claude environment
- Git for local installation
- Python 3 for the bundled security scanner

## Testing

Run the following command from the plugin directory:

```bash
python -m unittest discover -s tests
```

## Security and Privacy

GitHub Guardian uses read-only-by-default
workflows and avoids displaying detected secret
values in its scanner reports.

Always review suggested changes before applying
them to production systems.

## Limitations

- Skills are instruction-based workflows.
- The security scanner is heuristic and may
  produce false positives or miss vulnerabilities.
- Remote GitHub operations require an authorised
  GitHub integration or supplied repository data.
- No credentials or MCP servers are bundled.
- Claude runtime integration is pending validation.

## Roadmap

- GitHub MCP integration
- Advanced vulnerability detection
- Dedicated engineering agents
- Repository health scoring
- Automated dependency analysis
- Repository analytics dashboard

## Contributing

Issues, feature suggestions and pull requests
are welcome.

## Author

Vaishnavi Naidu

GitHub: https://github.com/vaisho3x


