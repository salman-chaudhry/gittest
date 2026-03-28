# Agent Skills Guide

Agent Skills are reusable, filesystem-based capabilities that extend Claude's functionality by packaging domain expertise and best practices into discoverable components.

## Overview

Skills serve as modular capabilities that transform general-purpose agents into specialists. Key benefits:

- **Specialize** Claude for specific domains
- **Reduce** instruction repetition
- **Compose** capabilities for complex workflows
- **Scale** reusable patterns across teams
- **Maintain** quality through embedded best practices

## Progressive Disclosure Architecture

Skills leverage staged information loading:

| Level | Content | Size | Loading |
|-------|---------|------|---------|
| Level 1 | Metadata (name, description) | ~100 tokens | Always loaded |
| Level 2 | Instructions | <5k tokens | Loaded when triggered |
| Level 3+ | Resources, examples | Unlimited | Loaded on-demand |

```mermaid
graph LR
    A[Metadata ~100 tokens] -->|Triggered| B[Instructions <5k tokens]
    B -->|On Demand| C[Resources Unlimited]

    style A fill:#3498DB,stroke:#333,color:#fff
    style B fill:#E67E22,stroke:#333,color:#fff
    style C fill:#E74C3C,stroke:#333,color:#fff
```

## Skill Types & Locations

| Type | Scope | Location |
|------|-------|----------|
| Enterprise | Organization-wide | Managed settings |
| Personal | All projects | `~/.claude/skills/` |
| Project | Current project | `.claude/skills/` |
| Plugin | Bundled with plugin | Plugin directory |

## Creating Custom Skills

Skills require a `SKILL.md` file with YAML frontmatter:

```yaml
---
name: my-skill
description: What this skill does and when to use it
---

# Skill Instructions

Your detailed instructions here...
```

### Optional Frontmatter Fields

```yaml
---
name: my-skill
description: Description for auto-invocation
model: sonnet                    # Model override
effort: high                     # Thinking effort
disable-model-invocation: true   # User-only invocation
user-invocable: false            # Claude-only (background)
context: fork                    # Run in subagent
allowed-tools: Read, Grep, Glob  # Tool restrictions
---
```

## Invocation Control

| Mode | Setting | Use Case |
|------|---------|----------|
| Both (default) | None | General capabilities |
| User-only | `disable-model-invocation: true` | Operations with side effects |
| Claude-only | `user-invocable: false` | Background knowledge |

## Dynamic Features

### String Substitutions
- `$ARGUMENTS` - User-provided arguments
- `${CLAUDE_SESSION_ID}` - Current session ID
- `` !`command` `` - Dynamic command output

### Subagent Execution
```yaml
---
context: fork
context-agent-type: Explore
---
```

## Example Skills in This Folder

| Skill | Description |
|-------|-------------|
| [code-review/](code-review/) | Structured code review analysis |
| [doc-generator/](doc-generator/) | API documentation generation |
| [brand-voice/](brand-voice/) | Brand voice consistency |
| [refactor/](refactor/) | Systematic code refactoring |
| [blog-draft/](blog-draft/) | Blog post drafting workflow |
| [claude-md/](claude-md/) | CLAUDE.md best practices |
