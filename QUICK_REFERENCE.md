# Quick Reference Card

## Installation Commands

### Slash Commands
```bash
cp 01-slash-commands/*.md .claude/commands/       # All commands
cp 01-slash-commands/optimize.md .claude/commands/ # Specific
```

### Memory
```bash
cp 02-memory/project-CLAUDE.md ./CLAUDE.md         # Project
cp 02-memory/personal-CLAUDE.md ~/.claude/CLAUDE.md # Personal
```

### Skills
```bash
cp -r 03-skills/code-review ~/.claude/skills/  # Personal
cp -r 03-skills/code-review .claude/skills/    # Project
```

### Subagents
```bash
cp 04-subagents/*.md .claude/agents/           # All agents
cp 04-subagents/code-reviewer.md .claude/agents/ # Specific
```

### MCP
```bash
export GITHUB_TOKEN="your_token"
cp 05-mcp/github-mcp.json .mcp.json           # Project scope
```

### Hooks
```bash
mkdir -p ~/.claude/hooks
cp 06-hooks/*.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/*.sh
```

### Plugins
```bash
/plugin install pr-review
/plugin install devops-automation
/plugin install documentation
```

---

## Feature Cheat Sheet

| Feature | Install Path | Usage |
|---------|--------------|-------|
| **Slash Commands** | `.claude/commands/*.md` | `/command-name` |
| **Memory** | `./CLAUDE.md` | Auto-loaded |
| **Skills** | `.claude/skills/*/SKILL.md` | Auto-invoked |
| **Subagents** | `.claude/agents/*.md` | Auto-delegated |
| **MCP** | `.mcp.json` | `/mcp__server__action` |
| **Hooks** | Settings JSON | Event-triggered |
| **Plugins** | `/plugin install` | Bundles all |
| **Checkpoints** | Built-in | `Esc+Esc` or `/rewind` |
| **Planning Mode** | Built-in | `/plan <task>` |
| **Permission Modes** | Built-in | `--permission-mode` |

---

## Common Use Cases

### Code Review
```bash
# Slash command
/optimize

# Subagent (auto-delegated)
# "Review this code for issues"

# Skill (auto-invoked)
cp -r 03-skills/code-review ~/.claude/skills/
```

### Documentation
```bash
/generate-api-docs
# Or use the doc-generator skill
cp -r 03-skills/doc-generator ~/.claude/skills/
```

### Safe Refactoring
```bash
# Checkpoints are automatic
# Try refactoring, rewind if needed
# Press Esc+Esc to go back
```

### CI/CD Integration
```bash
claude -p "Run tests" --permission-mode dontAsk
claude -p "Analyze code" --output-format json
```

---

## File Locations

```
Project/
├── .claude/
│   ├── commands/      # Slash commands
│   ├── agents/        # Subagents
│   ├── skills/        # Project skills
│   └── settings.json  # Project settings
├── .mcp.json          # MCP config
└── CLAUDE.md          # Project memory

Home/
├── .claude/
│   ├── commands/      # Personal commands
│   ├── agents/        # Personal agents
│   ├── skills/        # Personal skills
│   ├── hooks/         # Hook scripts
│   ├── settings.json  # User settings
│   └── CLAUDE.md      # Personal memory
└── .claude.json       # Personal MCP config
```

---

## Learning Path

| Day | Focus | Action |
|-----|-------|--------|
| Day 1 | Slash Commands | Install optimize.md, try `/optimize` |
| Day 2-3 | Memory + Subagents | Create CLAUDE.md, install agents |
| Day 4-5 | MCP | Set up GitHub integration |
| Week 2 | Skills | Install code-review skill |
| Week 3+ | Plugins | Install PR review plugin |

---

## Tips & Tricks

- Start simple with slash commands, build up gradually
- Always commit CLAUDE.md to version control
- Test hooks in safe environments first
- Use `/plan` for complex multi-step tasks
- Name sessions for easy resumption (`claude -n "feature"`)
- Use checkpoints as safety nets during experimentation

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Commands not found | Check `.claude/commands/` placement |
| Memory not loading | Verify `CLAUDE.md` in project root |
| Hooks not triggering | Check file permissions (`chmod +x`) |
| MCP errors | Verify environment variables and JSON syntax |
| Permission issues | Try `--permission-mode plan` for testing |
