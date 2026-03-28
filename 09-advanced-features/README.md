# Advanced Features

Comprehensive guide to Claude Code's advanced capabilities.

## Table of Contents

1. [Planning Mode](#planning-mode)
2. [Extended Thinking](#extended-thinking)
3. [Auto Mode](#auto-mode)
4. [Background Tasks](#background-tasks)
5. [Scheduled Tasks](#scheduled-tasks)
6. [Permission Modes](#permission-modes)
7. [Headless Mode](#headless-mode)
8. [Session Management](#session-management)
9. [Best Practices](#best-practices)

## Planning Mode

Two-phase approach: Claude creates a detailed plan, then executes after approval.

### Activation

| Method | Usage |
|--------|-------|
| Slash command | `/plan Implement user authentication system` |
| CLI flag | `claude --permission-mode plan` |
| Keyboard shortcut | `Shift + Tab` to toggle |

### Best For
- Complex multi-file refactoring
- New feature implementations
- Architectural changes
- Database migrations
- Major API redesigns

## Extended Thinking

Deep, step-by-step reasoning for complex problems.

### Activation

| Method | Usage |
|--------|-------|
| Keyboard shortcut | `Option + T` (macOS) / `Alt + T` (Linux/Win) |
| Environment variable | `MAX_THINKING_TOKENS=16000` |
| Slash command | `/effort high` |
| CLI flag | `claude --effort high "complex task"` |

### Effort Levels (Opus 4.6)
- **Low** (○) - Quick responses
- **Medium** (◐) - Balanced
- **High** (●) - Deep reasoning
- **Max** - Maximum thinking

## Auto Mode

Research preview using a background safety classifier to review each action.

### Activation

```bash
claude --enable-auto-mode
claude --permission-mode auto
# Or: Shift+Tab in REPL to cycle modes
```

### Decision Order
1. Explicit allow/deny rules
2. Read-only operations and edits auto-approved
3. Background classifier review
4. Fallback to prompting after 3 consecutive or 20 total blocks

### Default Blocked
- Pipe-to-shell installs
- Sending sensitive data externally
- Production deploys
- Mass deletion
- IAM changes
- Force push to main

### Default Allowed
- Local file operations
- Declared dependency installs
- Read-only HTTP requests
- Pushing to current branch

## Background Tasks

Long-running operations that execute without blocking conversation.

### Management Commands

| Command | Purpose |
|---------|---------|
| `/task list` | Show all active tasks |
| `/task status [id]` | Check progress |
| `/task show [id]` | View output |
| `/task cancel [id]` | Cancel task |

## Scheduled Tasks

Recurring prompts on schedules (v2.1.72+).

```bash
/loop 5m check if deployment finished
/loop check build status every 30 minutes
remind me at 3pm to push release branch
in 45 minutes, run integration tests
```

## Permission Modes

| Mode | Description |
|------|-------------|
| `default` | Ask for approval on risky actions |
| `acceptEdits` | Auto-accept file edits |
| `plan` | Read-only analysis |
| `dontAsk` | Accept all except risky |
| `auto` | Background classifier decides |
| `bypassPermissions` | Accept all (requires `--dangerously-skip-permissions`) |

## Headless Mode (Print Mode)

Non-interactive mode for scripts and CI/CD:

```bash
# Single query
claude -p "Run all tests and report"

# With permission mode
claude -p "Run tests" --permission-mode dontAsk

# With output format
claude -p "Analyze code" --output-format json

# With spending limit
claude -p "Full analysis" --max-budget-usd 5.00
```

## Session Management

```bash
claude -c                    # Continue most recent
claude -r "session-id"       # Resume by ID
claude -n "feature-work"     # Name current session
/resume                      # Resume interactively
/rename "new-name"           # Rename session
/fork                        # Fork session
```

## Best Practices

- Use planning mode for complex multi-step tasks
- Enable extended thinking for architectural decisions
- Use background tasks for long-running operations
- Set appropriate permission modes for different workflows
- Name sessions for easy resumption
- Use checkpoints as safety nets during experimentation

## Example Files

| File | Description |
|------|-------------|
| [config-examples.json](config-examples.json) | Configuration examples |
| [planning-mode-examples.md](planning-mode-examples.md) | Planning mode examples |
