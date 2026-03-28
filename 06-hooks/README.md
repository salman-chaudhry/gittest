# Hooks Guide

Hooks are automated scripts that execute in response to specific events during Claude Code sessions, enabling automation, validation, permissions management, and custom workflows.

## Overview

```mermaid
graph LR
    A[Event Occurs] --> B{Hook Configured?}
    B -->|Yes| C[Execute Hook]
    B -->|No| D[Continue]
    C --> E{Exit Code}
    E -->|0 Success| D
    E -->|2 Block| F[Block Action]

    style A fill:#4A90D9,stroke:#333,color:#fff
    style F fill:#E74C3C,stroke:#333,color:#fff
```

## Configuration

Hooks are defined in settings files:

```json
// ~/.claude/settings.json or .claude/settings.json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "/path/to/hook.sh"
          }
        ]
      }
    ]
  }
}
```

## Hook Types

| Type | Description | Added |
|------|-------------|-------|
| **Command** | Execute shell commands via JSON stdin/stdout | v1.0 |
| **HTTP** | POST to webhook endpoints | v2.1.63 |
| **Prompt** | LLM-evaluated single-turn prompts | v2.1+ |
| **Agent** | Subagent-based verification with multi-step reasoning | v2.1+ |

## Hook Events (25 total)

| Event | Description | Common Use |
|-------|-------------|------------|
| `SessionStart` | Session begins | Setup, environment check |
| `UserPromptSubmit` | User sends prompt | Input validation |
| `PreToolUse` | Before tool execution | Permission check |
| `PostToolUse` | After tool execution | Logging, formatting |
| `PermissionRequest` | Permission prompt shown | Auto-approve/deny |
| `Stop` | Claude stops responding | Quality check |
| `SubagentStart` | Subagent launched | Monitoring |
| `SubagentStop` | Subagent completes | Result validation |
| `SessionEnd` | Session ends | Cleanup |

## Input/Output

Hooks receive JSON via stdin:
```json
{
  "session_id": "...",
  "transcript_path": "...",
  "cwd": "...",
  "event": "PreToolUse",
  "tool_name": "Bash",
  "tool_input": { "command": "..." }
}
```

Exit codes:
- `0` = Success (continue)
- `2` = Blocking error (halt action)

## Component-Scoped Hooks

Hooks can be attached to specific skills or agents in their frontmatter.

## Example Scripts in This Folder

| File | Description |
|------|-------------|
| [format-code.sh](format-code.sh) | Auto-format code after edits |
| [pre-commit.sh](pre-commit.sh) | Run tests before commits |
| [security-scan.sh](security-scan.sh) | Scan for security issues |
| [log-bash.sh](log-bash.sh) | Log all bash commands |
| [notify-team.sh](notify-team.sh) | Notify team of actions |
| [validate-prompt.sh](validate-prompt.sh) | Validate user prompts |
| [context-tracker.py](context-tracker.py) | Track context usage |
| [context-tracker-tiktoken.py](context-tracker-tiktoken.py) | Track context with tiktoken |
| [auto-adapt-mode.py](auto-adapt-mode.py) | Auto-adapt permission mode |
