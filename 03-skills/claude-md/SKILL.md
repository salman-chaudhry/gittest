---
name: claude-md-best-practices
description: "Guide creation of optimal CLAUDE.md files for AI agent onboarding. Use when users want to create, improve, or review their CLAUDE.md project memory files."
---

# CLAUDE.md Best Practices

## Core Philosophy

CLAUDE.md is the only file automatically included in every conversation. It serves as the primary context layer for AI agents.

## Key Principles

### Brevity Over Comprehensiveness
- Target under 300 lines, ideally under 100
- Every line must justify its inclusion
- If it can be a config file, it should be

### Universal Relevance Only
- Only information applicable to ALL development sessions
- Task-specific guidance belongs in separate files or `.claude/rules/`

### Avoid Deterministic Tool Duplication
- Style rules belong in prettier/eslint configs, not CLAUDE.md
- Build commands belong in package.json scripts
- Don't duplicate what tooling already enforces

## Recommended Structure (WHAT/WHY/HOW)

```markdown
# Project Name

## WHAT
- Technology stack and key dependencies
- Directory organization
- Key components and their relationships

## WHY
- Project purpose and goals
- Architectural rationales
- Key design decisions

## HOW
- Development workflow (build, test, deploy)
- Critical gotchas and workarounds
- Non-obvious conventions
```

## Anti-Patterns

| Anti-Pattern | Better Alternative |
|-------------|-------------------|
| Code snippets | `file:line` references |
| Auto-generated content | Hand-curated essentials |
| Style guidelines | Prettier/ESLint configs |
| Documentation about Claude | Focus on your project |
| Generic best practices | Project-specific conventions |
| Long lists of rules | Concise, high-impact rules |

## Progressive Disclosure

For complex projects, use `@` imports:

```markdown
# Core context here (keep short)

@docs/architecture.md
@docs/conventions.md
```

Or use `.claude/rules/` for path-specific rules.
