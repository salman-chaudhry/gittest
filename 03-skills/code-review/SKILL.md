---
name: code-review-specialist
description: "Perform comprehensive code reviews focusing on security, performance, quality, and maintainability. Use when users request code evaluation, pull request analysis, security assessment, or performance optimization guidance."
---

# Code Review Specialist

Deliver structured analysis across four primary dimensions:

## Security Focus
- Authentication mechanisms and data exposure risks
- Injection vulnerabilities (SQL, XSS, command injection)
- Cryptographic implementations
- Sensitive information handling (secrets, PII)

## Performance Evaluation
- Algorithmic efficiency (Big O analysis)
- Memory usage optimization
- Database query refinement
- Caching strategies
- Concurrency concerns

## Quality Standards
- SOLID principles adherence
- Design pattern implementation
- Naming practices and consistency
- Documentation completeness
- Test coverage adequacy

## Maintainability Metrics
- Readability assessment
- Function length (target: under 50 lines)
- Cyclomatic complexity
- Dependency management
- Type safety validation

## Review Template

```markdown
## Code Review Summary

**Overall Quality Score**: [1-5] / 5

### Critical Issues
| # | Location | Severity | Description |
|---|----------|----------|-------------|
| 1 | file:line | Critical/High/Medium | Description |

### Security
- [ ] No hardcoded secrets
- [ ] Input validation present
- [ ] Authentication checks in place
- [ ] No injection vulnerabilities

### Performance
- [ ] No O(n²) or worse in hot paths
- [ ] Efficient database queries
- [ ] Appropriate caching

### Recommendations
1. [Specific actionable recommendation with code example]
2. [...]
```
