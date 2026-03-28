# Claude Code How-To Guide

A structured, visual, example-driven guide for mastering Claude Code. Learn to leverage every Claude Code feature through real-world templates you can copy into your project today.

## Why This Guide?

| Official Docs | This Guide |
|---------------|------------|
| Feature descriptions | Visual tutorials with Mermaid diagrams |
| API references | Production-ready templates |
| Changelog updates | Guided learning path |

## Quick Start (15 Minutes)

```bash
# Clone the repository
git clone https://github.com/salman-chaudhry/gittest.git
cd gittest

# Install a slash command
cp 01-slash-commands/optimize.md .claude/commands/

# Try it in Claude Code
/optimize
```

## Learning Modules

| # | Module | Level | Time | Description |
|---|--------|-------|------|-------------|
| 01 | [Slash Commands](01-slash-commands/) | Beginner | 1h | User-invoked shortcuts and custom commands |
| 02 | [Memory](02-memory/) | Beginner | 1h | Persistent context with CLAUDE.md files |
| 03 | [Skills](03-skills/) | Intermediate | 1.5h | Reusable AI capabilities and auto-invoked patterns |
| 04 | [Subagents](04-subagents/) | Intermediate | 1.5h | Specialized AI assistant definitions |
| 05 | [MCP](05-mcp/) | Intermediate | 1.5h | Model Context Protocol configurations |
| 06 | [Hooks](06-hooks/) | Intermediate | 1.5h | Event-driven automation scripts |
| 07 | [Plugins](07-plugins/) | Advanced | 2h | Bundled feature collections |
| 08 | [Checkpoints](08-checkpoints/) | Beginner | 0.5h | Session snapshots and rewind |
| 09 | [Advanced Features](09-advanced-features/) | Advanced | 2h | Planning mode, extended thinking, background tasks |
| 10 | [CLI](10-cli/) | Beginner | 1h | Command-line interface reference |

**Total: ~13 hours for complete mastery**

## Architecture Overview

```mermaid
graph TD
    A[Claude Code] --> B[Slash Commands]
    A --> C[Memory System]
    A --> D[Skills]
    A --> E[Subagents]
    A --> F[MCP Servers]
    A --> G[Hooks]
    A --> H[Plugins]

    B --> I[User-Invoked Shortcuts]
    C --> J[CLAUDE.md Hierarchy]
    D --> K[Auto-Invoked Capabilities]
    E --> L[Specialized Assistants]
    F --> M[External Tools & APIs]
    G --> N[Event-Driven Automation]
    H --> O[Bundled Collections]

    style A fill:#4A90D9,stroke:#333,color:#fff
    style H fill:#E74C3C,stroke:#333,color:#fff
```

## Feature Overview

| Feature | Install Path | Usage |
|---------|--------------|-------|
| **Slash Commands (55+)** | `.claude/commands/*.md` | `/command-name` |
| **Memory** | `./CLAUDE.md` | Auto-loaded |
| **Skills** | `.claude/skills/*/SKILL.md` | Auto-invoked |
| **Subagents** | `.claude/agents/*.md` | Auto-delegated |
| **MCP** | `.mcp.json` or `~/.claude.json` | `/mcp__server__action` |
| **Hooks (25 events)** | `~/.claude/hooks/*.sh` | Event-triggered |
| **Plugins** | Via `/plugin install` | Bundles all features |
| **Checkpoints** | Built-in | `Esc+Esc` or `/rewind` |
| **Planning Mode** | Built-in | `/plan <task>` |

## File Locations Reference

```
Your Project/
├── .claude/
│   ├── commands/      # Slash commands
│   ├── agents/        # Subagents
│   ├── skills/        # Project skills
│   └── settings.json  # Project settings (hooks, etc.)
├── .mcp.json          # MCP configuration (project scope)
├── CLAUDE.md          # Project memory
└── src/
    └── api/
        └── CLAUDE.md  # Directory-specific memory

User Home/
├── .claude/
│   ├── commands/      # Personal commands
│   ├── agents/        # Personal agents
│   ├── skills/        # Personal skills
│   ├── hooks/         # Hook scripts
│   ├── settings.json  # User settings
│   └── CLAUDE.md      # Personal memory
└── .claude.json       # Personal MCP config (user scope)
```

## Additional Resources

- [CATALOG.md](CATALOG.md) - Complete feature reference (117+ features)
- [LEARNING-ROADMAP.md](LEARNING-ROADMAP.md) - Structured learning path
- [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Quick reference card
- [INDEX.md](INDEX.md) - Complete file index

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## License

MIT License - See [LICENSE](LICENSE) for details.
