# Claude Code Feature Catalog

Complete reference of 117+ Claude Code features organized by category.

## Slash Commands (55+ built-in + 8 custom)

### Built-in Commands

| Category | Commands |
|----------|----------|
| **Help & Info** | `/help`, `/cost`, `/status`, `/version` |
| **Session** | `/clear`, `/compact`, `/resume`, `/rename`, `/fork` |
| **Configuration** | `/config`, `/model`, `/theme`, `/vim`, `/effort` |
| **Development** | `/diff`, `/branch`, `/plan`, `/checkpoint`, `/rewind` |
| **Memory** | `/init`, `/memory` |
| **MCP** | `/mcp` |
| **Plugins** | `/plugin` |
| **Tasks** | `/task`, `/loop` |
| **Voice** | `/voice` |

### Custom Commands (This Repo)

| Command | File | Description |
|---------|------|-------------|
| `/optimize` | `01-slash-commands/optimize.md` | Performance analysis |
| `/pr` | `01-slash-commands/pr.md` | PR preparation |
| `/commit` | `01-slash-commands/commit.md` | Smart commit |
| `/push-all` | `01-slash-commands/push-all.md` | Stage, commit, push |
| `/generate-api-docs` | `01-slash-commands/generate-api-docs.md` | API documentation |
| `/setup-ci-cd` | `01-slash-commands/setup-ci-cd.md` | CI/CD pipeline |
| `/unit-test-expand` | `01-slash-commands/unit-test-expand.md` | Test coverage |
| `/doc-refactor` | `01-slash-commands/doc-refactor.md` | Doc restructuring |

## Permission Modes (6)

| Mode | Description | Flag |
|------|-------------|------|
| `default` | Prompted for risky actions | Default |
| `acceptEdits` | Auto-accept file edits | `--permission-mode acceptEdits` |
| `plan` | Read-only analysis | `--permission-mode plan` |
| `dontAsk` | Accept all except risky | `--permission-mode dontAsk` |
| `auto` | Background classifier | `--enable-auto-mode` |
| `bypassPermissions` | Accept everything | `--dangerously-skip-permissions` |

## Subagents (6 built-in + 8 custom)

### Built-in

| Agent | Purpose | Model |
|-------|---------|-------|
| general-purpose | Complex multi-step tasks | Default |
| Plan | Research and planning | Default |
| Explore | Read-only codebase analysis | Haiku |
| Bash | Terminal commands | Default |
| statusline-setup | Configure status line | Default |
| Claude Code Guide | Feature questions | Haiku |

### Custom (This Repo)

| Agent | File |
|-------|------|
| code-reviewer | `04-subagents/code-reviewer.md` |
| test-engineer | `04-subagents/test-engineer.md` |
| documentation-writer | `04-subagents/documentation-writer.md` |
| debugger | `04-subagents/debugger.md` |
| secure-reviewer | `04-subagents/secure-reviewer.md` |
| implementation-agent | `04-subagents/implementation-agent.md` |
| data-scientist | `04-subagents/data-scientist.md` |
| clean-code-reviewer | `04-subagents/clean-code-reviewer.md` |

## Skills (5 bundled + 6 custom)

### Bundled Skills
- `/simplify` - Review and simplify code
- `/loop` - Recurring tasks
- `/claude-api` - Claude API assistance
- `/voice` - Voice dictation
- `/browse` - Web browsing

### Custom (This Repo)

| Skill | Path |
|-------|------|
| code-review-specialist | `03-skills/code-review/` |
| api-documentation-generator | `03-skills/doc-generator/` |
| brand-voice-guardian | `03-skills/brand-voice/` |
| systematic-refactoring | `03-skills/refactor/` |
| blog-draft-writer | `03-skills/blog-draft/` |
| claude-md-best-practices | `03-skills/claude-md/` |

## MCP Servers

### Example Configurations

| Config | File |
|--------|------|
| GitHub | `05-mcp/github-mcp.json` |
| Database | `05-mcp/database-mcp.json` |
| Filesystem | `05-mcp/filesystem-mcp.json` |
| Multi-server | `05-mcp/multi-mcp.json` |

## Hooks (25 events + 9 examples)

### Events

| Event | Description |
|-------|-------------|
| SessionStart | Session begins |
| UserPromptSubmit | User sends prompt |
| PreToolUse | Before tool execution |
| PostToolUse | After tool execution |
| PermissionRequest | Permission prompt shown |
| Stop | Claude stops responding |
| SubagentStart | Subagent launched |
| SubagentStop | Subagent completes |
| SessionEnd | Session ends |

### Example Scripts

| Script | File |
|--------|------|
| Auto-format | `06-hooks/format-code.sh` |
| Pre-commit tests | `06-hooks/pre-commit.sh` |
| Security scan | `06-hooks/security-scan.sh` |
| Bash logging | `06-hooks/log-bash.sh` |
| Team notification | `06-hooks/notify-team.sh` |
| Prompt validation | `06-hooks/validate-prompt.sh` |
| Context tracking | `06-hooks/context-tracker.py` |
| Tiktoken tracking | `06-hooks/context-tracker-tiktoken.py` |
| Auto-adapt mode | `06-hooks/auto-adapt-mode.py` |

## Memory (7 types + 3 examples)

### Types

| Type | Location |
|------|----------|
| Managed Policy | System-level CLAUDE.md |
| Managed Drop-ins | `managed-settings.d/` |
| Project Memory | `./CLAUDE.md` |
| Project Rules | `.claude/rules/*.md` |
| User Memory | `~/.claude/CLAUDE.md` |
| User Rules | `~/.claude/rules/*.md` |
| Auto Memory | `~/.claude/projects/*/memory/` |

### Examples

| Template | File |
|----------|------|
| Project memory | `02-memory/project-CLAUDE.md` |
| Personal memory | `02-memory/personal-CLAUDE.md` |
| API directory | `02-memory/directory-api-CLAUDE.md` |

## Plugins (3 examples)

| Plugin | Path | Commands |
|--------|------|----------|
| PR Review | `07-plugins/pr-review/` | `/review-pr` |
| DevOps | `07-plugins/devops-automation/` | `/deploy`, `/rollback`, `/status` |
| Documentation | `07-plugins/documentation/` | `/generate-docs` |

## Installation Paths

| Feature | Personal | Team (Project) |
|---------|----------|----------------|
| Commands | `~/.claude/commands/` | `.claude/commands/` |
| Skills | `~/.claude/skills/` | `.claude/skills/` |
| Agents | `~/.claude/agents/` | `.claude/agents/` |
| Memory | `~/.claude/CLAUDE.md` | `./CLAUDE.md` |
| Rules | `~/.claude/rules/` | `.claude/rules/` |
| MCP | `~/.claude.json` | `.mcp.json` |
| Settings | `~/.claude/settings.json` | `.claude/settings.json` |
