# Checkpoints and Rewind

Checkpoints enable you to preserve conversation state and return to earlier points in Claude Code sessions.

## Overview

Snapshots capture conversation data including messages, file modifications, tool usage, and session context.

## Key Concepts

| Concept | Description |
|---------|-------------|
| **Checkpoint** | Conversation state snapshot including messages, files, and context |
| **Rewind** | Navigation back to prior checkpoints, eliminating subsequent changes |
| **Branch Point** | Checkpoint serving as foundation for exploring multiple directions |

## Accessing Checkpoints

- **Keyboard Shortcut**: Press `Esc` twice
- **Slash Commands**: `/rewind` or `/checkpoint`

## Rewind Options

When rewinding, five choices appear:

1. Restore code and conversation
2. Restore conversation only
3. Restore code only
4. Summarize from this point forward
5. Cancel operation

## Automatic Checkpoints

- Created with every user prompt
- Persist across sessions
- Automatically removed after 30 days

## Use Cases

| Scenario | Workflow |
|----------|----------|
| Exploring Approaches | Save -> Try A -> Save -> Rewind -> Try B -> Compare |
| Safe Refactoring | Save -> Refactor -> Test -> Rewind if needed |
| A/B Testing | Save -> Design A -> Rewind -> Design B -> Compare |
| Mistake Recovery | Issue detected -> Rewind to last stable state |

## Configuration

```json
{
  "autoCheckpoint": true
}
```

## Best Practices

**Do:**
- Review checkpoints before rewinding
- Use rewind for directional exploration
- Maintain checkpoints for comparison
- Understand restoration options

**Don't:**
- Depend solely on checkpoints for code safety
- Expect filesystem operation tracking
- Substitute checkpoints for version control

## Limitations

- Bash operations (`rm`, `mv`, `cp`) remain untracked
- External edits outside Claude Code aren't captured
- Not a git replacement

## Quick Start

1. Work normally (automatic checkpoint creation)
2. Press `Esc` twice or use `/rewind`
3. Select checkpoint from list
4. Choose restoration approach
5. Continue working from that point

## Example Files

| File | Description |
|------|-------------|
| [checkpoint-examples.md](checkpoint-examples.md) | Practical checkpoint examples |
