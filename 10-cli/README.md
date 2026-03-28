# CLI Reference

The Claude Code CLI is the primary interface for interacting with Claude Code.

## Architecture

```mermaid
graph TD
    A[Terminal] --> B[Claude Code CLI]
    B --> C[Interactive REPL]
    B --> D[Print Mode / SDK]
    B --> E[Session Resume]
    C --> F[Claude API]
    D --> F
    E --> F
    F --> G[Output]

    style A fill:#333,stroke:#333,color:#fff
    style B fill:#4A90D9,stroke:#333,color:#fff
    style F fill:#E74C3C,stroke:#333,color:#fff
```

## Core Commands

| Command | Description |
|---------|-------------|
| `claude` | Start interactive REPL |
| `claude "query"` | REPL with initial prompt |
| `claude -p "query"` | Print mode (query then exit) |
| `cat file \| claude -p "query"` | Process piped content |
| `claude -c` | Continue most recent conversation |
| `claude -c -p "query"` | Continue in print mode |
| `claude -r "<session>" "query"` | Resume session by ID/name |
| `claude update` | Update to latest version |
| `claude mcp` | Configure MCP servers |
| `claude mcp serve` | Run as MCP server |
| `claude agents` | List configured subagents |
| `claude auto-mode defaults` | Print auto mode rules |
| `claude remote-control` | Start Remote Control server |
| `claude plugin` | Manage plugins |
| `claude auth login/logout/status` | Authentication commands |

## Core Flags

### Session & Mode Flags

| Flag | Description |
|------|-------------|
| `-p, --print` | Print without interactive mode |
| `-c, --continue` | Load recent conversation |
| `-r, --resume` | Resume specific session |
| `-w, --worktree` | Isolated git worktree |
| `-n, --name` | Session display name |
| `--from-pr <number>` | Resume sessions linked to PR |
| `--remote 'task'` | Create web session |
| `--teleport` | Resume web session locally |
| `--bare` | Minimal mode (skip hooks, skills, plugins, MCP) |
| `--enable-auto-mode` | Unlock auto permission mode |

### Model & Configuration

| Flag | Description |
|------|-------------|
| `--model` | Select model (sonnet/opus/haiku) |
| `--effort` | Thinking effort (low/medium/high/max) |
| `--permission-mode` | Begin in specified mode |
| `--system-prompt` | Replace default system prompt |
| `--append-system-prompt` | Add to default prompt |
| `--system-prompt-file` | Load prompt from file |

### Tool & Permission Management

| Flag | Description |
|------|-------------|
| `--tools` | Restrict available built-in tools |
| `--allowedTools` | Execute without prompting |
| `--disallowedTools` | Remove from context |
| `--dangerously-skip-permissions` | Skip all prompts |

### Output & Format

| Flag | Description |
|------|-------------|
| `--output-format` | text, json, stream-json |
| `--input-format` | text, stream-json |
| `--verbose` | Enable verbose logging |
| `--json-schema` | Validated JSON output |
| `--max-budget-usd` | Spending limit (print mode) |

### Workspace & Directory

| Flag | Description |
|------|-------------|
| `--add-dir` | Additional working directories |
| `--setting-sources` | Comma-separated sources |
| `--settings` | Load from file/JSON |
| `--plugin-dir` | Load plugins (repeatable) |

### MCP Configuration

| Flag | Description |
|------|-------------|
| `--mcp-config` | Load servers from JSON |
| `--strict-mcp-config` | Only use specified config |
| `--channels` | Subscribe to channel plugins |

### Advanced Flags

| Flag | Description |
|------|-------------|
| `--session-id` | Use specific session UUID |
| `--fork-session` | Create new session when resuming |
| `--chrome / --no-chrome` | Browser integration control |
| `--ide` | Auto-connect to IDE |
| `--max-turns` | Limit agentic turns |
| `--debug` | Debug mode |

## Interactive vs Print Mode

### Interactive Mode (`claude`)
- Multi-turn conversation
- Tab completion
- Command history
- Slash commands
- Checkpoints

### Print Mode (`claude -p`)
- Single query execution
- Scriptable operations
- Pipeable output
- JSON output support
- CI/CD integration

## Common Patterns

### CI/CD Integration
```bash
# Run tests and report
claude -p "Run all tests" --permission-mode dontAsk

# Code review
cat diff.patch | claude -p "Review this diff for issues"

# Generate documentation
claude -p "Generate API docs" --output-format json
```

### Session Management
```bash
# Name a session for later
claude -n "auth-feature"

# Resume later
claude -r "auth-feature"

# Fork to try alternatives
claude -r "auth-feature" --fork-session
```

### Model Selection
```bash
# Quick tasks
claude --model haiku -p "Format this JSON"

# Complex tasks
claude --model opus --effort high "Design auth system"

# Planning with execution
claude --model opusplan "Refactor the API layer"
```
