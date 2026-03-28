# Subagents Guide

Subagents are specialized AI assistants that Claude Code can delegate tasks to. Each operates with its own context window separate from the main conversation.

## Overview

```mermaid
graph TD
    A[Main Claude Session] --> B[Code Reviewer]
    A --> C[Test Engineer]
    A --> D[Documentation Writer]
    A --> E[Debugger]
    A --> F[Security Reviewer]

    style A fill:#4A90D9,stroke:#333,color:#fff
    style B fill:#E74C3C,stroke:#333,color:#fff
    style C fill:#2ECC71,stroke:#333,color:#fff
    style D fill:#9B59B6,stroke:#333,color:#fff
    style E fill:#E67E22,stroke:#333,color:#fff
    style F fill:#F39C12,stroke:#333,color:#fff
```

## Key Benefits

| Benefit | Description |
|---------|-------------|
| **Context Preservation** | Isolated operation prevents main conversation pollution |
| **Specialized Expertise** | Domain-specific system prompts and tool access |
| **Reusability** | Same agent definitions across projects |
| **Permission Control** | Restricted tool access per agent |
| **Scalability** | Parallel execution of multiple agents |

## Configuration

Subagents use YAML frontmatter followed by markdown system prompts:

```yaml
---
name: my-agent
description: What this agent specializes in
allowed-tools: Read, Grep, Glob
model: sonnet
---

# Agent Instructions

Your detailed system prompt here...
```

### Optional Fields

| Field | Description |
|-------|-------------|
| `name` | Agent identifier |
| `description` | When to use this agent |
| `allowed-tools` | Tool access restrictions |
| `model` | Model override (sonnet/opus/haiku) |
| `effort` | Thinking effort level |
| `context: fork` | Run in isolated subagent |
| `background: true` | Run in background |
| `worktree: true` | Use git worktree isolation |

## Built-in Subagents

| Agent | Purpose | Model |
|-------|---------|-------|
| **general-purpose** | Complex multi-step tasks | Default |
| **Plan** | Research and planning | Default |
| **Explore** | Read-only codebase analysis | Haiku |
| **Bash** | Terminal commands | Default |
| **statusline-setup** | Configure status line | Default |
| **Claude Code Guide** | Feature questions | Haiku |

## Usage Methods

1. **Automatic delegation** - Claude routes based on task description
2. **Explicit request** - "Use the code reviewer agent to..."
3. **@-mention** - `@code-reviewer review this file`
4. **CLI flag** - `claude --agent code-reviewer`

## Example Agents in This Folder

| File | Description |
|------|-------------|
| [code-reviewer.md](code-reviewer.md) | Comprehensive code review |
| [test-engineer.md](test-engineer.md) | Test writing and coverage |
| [documentation-writer.md](documentation-writer.md) | Documentation generation |
| [debugger.md](debugger.md) | Bug investigation and fixing |
| [secure-reviewer.md](secure-reviewer.md) | Security-focused review |
| [implementation-agent.md](implementation-agent.md) | Feature implementation |
| [data-scientist.md](data-scientist.md) | Data analysis and ML |
| [clean-code-reviewer.md](clean-code-reviewer.md) | Clean code principles |
