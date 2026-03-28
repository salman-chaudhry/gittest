# Memory Guide

Memory enables Claude to retain context across sessions and conversations. It exists as filesystem-based CLAUDE.md files in Claude Code.

## Overview

Memory in Claude Code provides persistent context that carries across multiple sessions. Unlike temporary context windows, memory files allow you to:

- Share project standards across your team
- Store personal development preferences
- Maintain directory-specific rules and configurations
- Import external documentation
- Version control memory as part of your project

## Memory Commands Quick Reference

| Command | Purpose | When to Use |
|---------|---------|-------------|
| `/init` | Initialize project memory | Starting new project, first-time CLAUDE.md setup |
| `/memory` | Edit memory files in editor | Extensive updates, reorganization |
| `#` prefix | Quick single-line memory add | Adding quick rules during conversation |
| `@path/to/file` | Import external content | Referencing existing documentation |

## Quick Start: Initializing Memory

### The `/init` Command

```bash
/init
```

What it does:
- Creates a new CLAUDE.md file in your project
- Establishes project conventions and guidelines
- Sets up the foundation for context persistence across sessions

### Quick Memory Updates with `#`

```
# Always use TypeScript strict mode in this project
# Prefer async/await over promise chains
# Run npm test before every commit
# Use kebab-case for file names
```

### The `/memory` Command

```bash
/memory
```

Opens your memory files in your system's default editor for comprehensive editing.

### Memory Imports

```markdown
# Project Documentation
See @README.md for project overview
See @package.json for available npm commands
See @docs/architecture.md for system design

# Import from home directory
@~/.claude/my-project-instructions.md
```

## Memory Architecture

### Memory Hierarchy (in order of precedence)

| Priority | Location | Scope | Shared |
|----------|----------|-------|--------|
| 1 (Highest) | Managed Policy (`/etc/claude-code/CLAUDE.md`) | Organization | Yes |
| 1.5 | Managed Drop-ins (`managed-settings.d/`) | Organization | Yes |
| 2 | Project Memory (`.claude/CLAUDE.md` or `./CLAUDE.md`) | Team | Yes (Git) |
| 3 | Project Rules (`.claude/rules/*.md`) | Team | Yes (Git) |
| 4 | User Memory (`~/.claude/CLAUDE.md`) | Personal | No |
| 5 | User Rules (`~/.claude/rules/*.md`) | Personal | No |
| 6 | Local Project Memory (`./CLAUDE.local.md`) | Personal | No |
| 7 (Lowest) | Auto Memory (`~/.claude/projects/<project>/memory/`) | Personal | No |

```mermaid
graph TD
    A[Managed Policy] --> B[Managed Drop-ins]
    B --> C[Project Memory]
    C --> D[Project Rules]
    D --> E[User Memory]
    E --> F[User Rules]
    F --> G[Local Project Memory]
    G --> H[Auto Memory]

    style A fill:#E74C3C,stroke:#333,color:#fff
    style C fill:#3498DB,stroke:#333,color:#fff
    style E fill:#2ECC71,stroke:#333,color:#fff
    style H fill:#9B59B6,stroke:#333,color:#fff
```

### Modular Rules System

Create organized, path-specific rules using `.claude/rules/`:

```
your-project/
├── .claude/
│   ├── CLAUDE.md
│   └── rules/
│       ├── code-style.md
│       ├── testing.md
│       ├── security.md
│       └── api/
│           ├── conventions.md
│           └── validation.md
```

### Path-Specific Rules with YAML Frontmatter

```yaml
---
paths: src/api/**/*.ts
---

# API Development Rules

- All API endpoints must include input validation
- Use Zod for schema validation
- Document all parameters and response types
- Include error handling for all operations
```

### Excluding CLAUDE.md Files

```json
{
  "claudeMdExcludes": [
    "packages/legacy-app/CLAUDE.md",
    "vendors/**/CLAUDE.md"
  ]
}
```

## Auto Memory

Auto memory is a persistent directory where Claude automatically records learnings during sessions.

- **Location**: `~/.claude/projects/<project>/memory/`
- **Entrypoint**: `MEMORY.md` (first 200 lines loaded at startup)
- **Topic files**: Loaded on demand (e.g., `debugging.md`, `api-conventions.md`)

```
~/.claude/projects/<project>/memory/
├── MEMORY.md              # Entrypoint (loaded at startup)
├── debugging.md           # Topic file (on demand)
├── api-conventions.md     # Topic file (on demand)
└── testing-patterns.md    # Topic file (on demand)
```

Requires Claude Code v2.1.59 or later.

## Example Files in This Folder

| File | Description |
|------|-------------|
| [project-CLAUDE.md](project-CLAUDE.md) | Project memory template |
| [personal-CLAUDE.md](personal-CLAUDE.md) | Personal memory template |
| [directory-api-CLAUDE.md](directory-api-CLAUDE.md) | Directory-specific API memory |
