---
name: review-pr
description: Run comprehensive PR review including code quality, security, and test coverage
allowed-tools: Read, Grep, Glob, Bash(git:*)
---

# PR Review

Perform a comprehensive review of the current PR:

1. **Code Quality**: Check for bugs, code smells, and maintainability issues
2. **Security**: Scan for vulnerabilities (OWASP Top 10)
3. **Test Coverage**: Verify adequate test coverage for changes
4. **Documentation**: Check that changes are properly documented
5. **Performance**: Identify potential performance regressions

Generate a structured review report with severity ratings and actionable feedback.
