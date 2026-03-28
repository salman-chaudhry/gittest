---
name: deploy
description: Deploy application to target environment
argument-hint: [environment]
allowed-tools: Bash(*)
---

# Deploy

Deploy to the specified environment: $ARGUMENTS

## Pre-deployment Checklist
1. Verify all tests pass
2. Check for uncommitted changes
3. Validate environment configuration
4. Create deployment backup

## Deployment Steps
1. Build application
2. Run smoke tests
3. Deploy to target
4. Verify health checks
5. Notify team
