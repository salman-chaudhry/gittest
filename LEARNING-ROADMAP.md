# Claude Code Learning Roadmap

A structured learning path from beginner to advanced Claude Code user.

## Self-Assessment

Answer these questions to find your starting level:

1. Have you used Claude Code's slash commands? (Y/N)
2. Do you have a CLAUDE.md file in your project? (Y/N)
3. Have you created custom skills or subagents? (Y/N)
4. Do you use MCP servers for external integrations? (Y/N)
5. Have you configured hooks for automation? (Y/N)
6. Have you used planning mode? (Y/N)
7. Do you use Claude Code in CI/CD pipelines? (Y/N)
8. Have you created or installed plugins? (Y/N)

**Results:**
- 0-2 Yes: Start at **Level 1: Beginner**
- 3-5 Yes: Start at **Level 2: Intermediate**
- 6-8 Yes: Start at **Level 3: Advanced**

---

## Level 1: Beginner (~3 hours)

### Module 1: Slash Commands (1 hour)
**Goal**: Use built-in and custom slash commands

```bash
# Read the guide
# See: 01-slash-commands/README.md

# Install your first command
cp 01-slash-commands/optimize.md .claude/commands/

# Try it
/optimize
```

**Checkpoint**: Can you create and use a custom slash command?

### Module 2: Memory (1 hour)
**Goal**: Set up persistent project context

```bash
# Initialize project memory
/init

# Or use the template
cp 02-memory/project-CLAUDE.md ./CLAUDE.md

# Customize for your project
# Edit CLAUDE.md with your standards
```

**Checkpoint**: Does Claude remember your project conventions across sessions?

### Module 3: Checkpoints & CLI Basics (1 hour)
**Goal**: Navigate sessions and use basic CLI features

```bash
# Learn checkpoint basics
# See: 08-checkpoints/README.md

# Practice: Make changes, then rewind
# Press Esc+Esc to open checkpoint interface

# CLI basics
claude -c              # Continue last session
claude -p "query"      # Print mode
```

**Checkpoint**: Can you rewind to a previous state?

---

## Level 2: Intermediate (~5 hours)

### Module 4: Skills (1.5 hours)
**Goal**: Create auto-invoked capabilities

```bash
# Install a skill
cp -r 03-skills/code-review .claude/skills/

# Skills auto-invoke based on context
# Just say: "Review this code for issues"

# Create your own: .claude/skills/my-skill/SKILL.md
```

**Checkpoint**: Does your skill auto-invoke when appropriate?

### Module 5: Subagents (1 hour)
**Goal**: Delegate to specialized agents

```bash
# Install an agent
cp 04-subagents/code-reviewer.md .claude/agents/

# Claude auto-delegates, or use @-mention:
# @code-reviewer review the auth module
```

**Checkpoint**: Can you see subagent delegation in action?

### Module 6: MCP (1.5 hours)
**Goal**: Connect to external tools

```bash
# Set up GitHub MCP
export GITHUB_TOKEN="your_token"
cp 05-mcp/github-mcp.json .mcp.json

# Use MCP tools
/mcp  # Configure interactively
```

**Checkpoint**: Can you query GitHub through Claude Code?

### Module 7: Hooks (1 hour)
**Goal**: Automate with event-driven scripts

```bash
# Install hooks
mkdir -p ~/.claude/hooks
cp 06-hooks/format-code.sh ~/.claude/hooks/
chmod +x ~/.claude/hooks/format-code.sh

# Configure in settings
# See: 06-hooks/README.md
```

**Checkpoint**: Does your hook trigger on the expected event?

---

## Level 3: Advanced (~5 hours)

### Module 8: Plugins (2 hours)
**Goal**: Use and create bundled feature collections

```bash
# Install a plugin
/plugin install pr-review

# Use bundled features
/review-pr

# Create your own plugin
# See: 07-plugins/README.md
```

**Checkpoint**: Can you install and use a plugin's bundled features?

### Module 9: Advanced Features (2 hours)
**Goal**: Master planning mode, auto mode, and advanced capabilities

```bash
# Planning mode
/plan Implement user authentication

# Extended thinking
/effort high

# Auto mode
claude --enable-auto-mode

# Background tasks
# See: 09-advanced-features/README.md
```

**Checkpoint**: Can you use planning mode for complex implementations?

### Module 10: CLI Mastery (1 hour)
**Goal**: Advanced CLI usage for automation and CI/CD

```bash
# Print mode for scripts
claude -p "Run tests and report" --output-format json

# Session management
claude -n "feature" && claude -r "feature"

# Model selection
claude --model opus --effort high "complex task"

# See: 10-cli/README.md
```

**Checkpoint**: Can you integrate Claude Code into a script or CI pipeline?

---

## Mastery Path

After completing all modules:

1. **Combine features**: Use skills + hooks + MCP together
2. **Create team standards**: Share CLAUDE.md and skills via Git
3. **Build custom plugins**: Package your workflows
4. **Automate workflows**: Use hooks and scheduled tasks
5. **Optimize**: Track context usage, tune effort levels
6. **Contribute**: Share your templates and skills with the community
