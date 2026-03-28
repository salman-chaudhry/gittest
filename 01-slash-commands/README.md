# Slash Commands

Slash commands are shortcuts that control Claude's behavior during an interactive session.

## Overview

Claude Code supports four types of slash commands:

1. **Built-in commands** - Provided by Claude Code itself
2. **Skills** - Custom commands defined in `.claude/commands/` or `.claude/skills/`
3. **Plugin commands** - Commands bundled with plugins
4. **MCP prompts** - Commands from MCP servers

## Built-in Commands

| Command | Description |
|---------|-------------|
| `/help` | Show help information |
| `/clear` | Clear conversation history |
| `/model` | Switch between models |
| `/config` | Open configuration |
| `/diff` | Show file changes |
| `/plan` | Enter planning mode |
| `/checkpoint` | Manage checkpoints |
| `/rewind` | Rewind to a checkpoint |
| `/memory` | Edit memory files |
| `/init` | Initialize project memory |
| `/cost` | Show token usage |
| `/branch` | Show git branch info |
| `/theme` | Change color theme |
| `/vim` | Toggle vim keybindings |
| `/compact` | Compact conversation |
| `/resume` | Resume a session |
| `/rename` | Rename current session |
| `/fork` | Fork current session |
| `/task` | Manage background tasks |
| `/mcp` | Configure MCP servers |
| `/plugin` | Manage plugins |
| `/effort` | Set thinking effort |
| `/loop` | Run recurring tasks |
| `/voice` | Voice dictation |

## Custom Commands (Skills)

Custom commands are defined as markdown files with YAML frontmatter. Place them in:
- `.claude/commands/` - Project-scoped commands
- `~/.claude/commands/` - Personal commands

> **Note**: Custom commands have been merged into the skills system. Files in `.claude/commands/` still work, but `.claude/skills/` is the current standard.

### Frontmatter Reference

```yaml
---
name: My Command
description: What this command does
argument-hint: [optional args]
allowed-tools: Bash(git:*), Read, Write
model: sonnet
disable-model-invocation: true  # User-only invocation
user-invocable: false           # Claude-only invocation
---
```

## Example Commands in This Folder

| File | Description |
|------|-------------|
| [optimize.md](optimize.md) | Analyze code for performance issues |
| [pr.md](pr.md) | Prepare a pull request |
| [commit.md](commit.md) | Create a git commit with context |
| [push-all.md](push-all.md) | Stage, commit, and push all changes |
| [generate-api-docs.md](generate-api-docs.md) | Generate API documentation |
| [setup-ci-cd.md](setup-ci-cd.md) | Set up CI/CD pipeline |
| [unit-test-expand.md](unit-test-expand.md) | Expand unit test coverage |
| [doc-refactor.md](doc-refactor.md) | Restructure project documentation |
