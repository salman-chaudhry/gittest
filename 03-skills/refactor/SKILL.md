---
name: systematic-refactoring
description: "Guide systematic code refactoring based on Martin Fowler's principles. Use when users want to refactor code, improve code quality, reduce technical debt, or restructure existing code."
---

# Systematic Refactoring Guide

> "Refactoring is the process of changing a software system in such a way that it does not alter the external behavior of the code yet improves its internal structure." -- Martin Fowler

## Core Principles

1. **Behavior Preservation**: External behavior must remain unchanged
2. **Small Steps**: Make tiny, testable changes
3. **Test-Driven**: Tests are the safety net
4. **Continuous**: Refactoring is ongoing, not a one-time event
5. **Collaborative**: User approval required at each phase

## Workflow

```
Phase 1: Research & Analysis
    -> Phase 2: Test Coverage Assessment
    -> Phase 3: Code Smell Identification
    -> Phase 4: Refactoring Plan Creation
    -> Phase 5: Incremental Implementation
    -> Phase 6: Review & Iteration
```

## Phase 3: Code Smell Identification

| Smell | Threshold | Refactoring |
|-------|-----------|-------------|
| Long Method | >30-50 lines | Extract Method |
| Duplicated Code | 2+ occurrences | Extract Method / Pull Up Method |
| Large Class | Too many responsibilities | Extract Class |
| Feature Envy | Method uses other class's data | Move Method |
| Primitive Obsession | Raw types for domain concepts | Replace with Value Object |
| Long Parameter List | 4+ parameters | Introduce Parameter Object |
| Data Clumps | Repeated field groups | Extract Class |
| Switch Statements | Complex conditionals | Replace with Polymorphism |
| Speculative Generality | Unused abstractions | Remove / Inline |
| Dead Code | Unreachable code | Delete |

## Safety Rules

1. **Never** refactor without tests (unless user acknowledges risk)
2. **Never** make big changes -- break into tiny steps
3. **Never** skip the test run after each change
4. **Never** continue if tests fail -- fix or rollback first
5. **Never** assume -- when in doubt, ask

## Implementation Golden Rule

```
Change -> Test -> Green? -> Commit -> Next step
```

Each commit should be atomic, reversible, and descriptive.
