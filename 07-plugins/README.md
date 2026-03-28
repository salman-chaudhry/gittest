# Claude Code Plugins

Plugins are bundled collections of customizations (slash commands, subagents, MCP servers, and hooks) that install with a single command.

## Overview

```mermaid
graph TD
    A[Plugin Package] --> B[Slash Commands]
    A --> C[Subagents]
    A --> D[MCP Servers]
    A --> E[Hooks]
    A --> F[Configuration]

    style A fill:#4A90D9,stroke:#333,color:#fff
```

## Plugin Architecture

Plugins bundle together:
- **Slash Commands** - User-invoked operations
- **Subagents** - Specialized AI assistants
- **MCP Servers** - External integrations
- **Hooks** - Event-driven automation
- **Configuration** - Default settings

## Plugin Types & Distribution

| Type | Scope | Shared | Authority |
|------|-------|--------|-----------|
| Official | Global | All users | Anthropic |
| Community | Public | All users | Community |
| Organization | Internal | Team | Company |
| Personal | Individual | Single user | Developer |

## Plugin File Organization

```
my-plugin/
├── .claude-plugin/
│   └── plugin.json       # Manifest
├── commands/              # Slash commands
├── agents/                # Subagents
├── skills/                # Agent skills
├── hooks/                 # Event handlers
├── mcp/                   # Server configs
├── templates/             # Document templates
├── scripts/               # Utility scripts
├── settings.json          # Default config
├── .mcp.json              # MCP config
└── README.md              # Documentation
```

## Plugin Manifest

```json
{
  "name": "my-plugin",
  "description": "What this plugin does",
  "version": "1.0.0",
  "author": "Your Name",
  "homepage": "https://github.com/...",
  "license": "MIT"
}
```

## Installation

```bash
/plugin install pr-review
/plugin install devops-automation
/plugin install documentation
```

## Plugin Options (v2.1.83+)

Plugins declare user-configurable options via `userConfig` in the manifest. Options marked `sensitive: true` are stored in the system keychain.

## Persistent Plugin Data (v2.1.78+)

The `${CLAUDE_PLUGIN_DATA}` environment variable provides a persistent state directory unique per plugin.

## Inline Plugin via Settings (v2.1.80+)

Plugins can be defined inline in settings files using `source: 'settings'`.

## Example Plugins in This Folder

| Plugin | Description |
|--------|-------------|
| [pr-review/](pr-review/) | Complete PR review workflow |
| [devops-automation/](devops-automation/) | Deployment and operations |
| [documentation/](documentation/) | Documentation generation |
