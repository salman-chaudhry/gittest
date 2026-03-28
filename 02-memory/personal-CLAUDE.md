# Personal Memory Template

## My Preferences

### Coding Style
- Prefer functional programming patterns
- Use async/await over promise chains
- Prefer named exports over default exports
- Use descriptive variable names (no single-letter vars except loop indices)

### Editor & Tools
- Primary editor: VS Code
- Terminal: zsh with oh-my-zsh
- Package manager: pnpm
- Node version manager: nvm

### Communication
- Prefer concise explanations
- Show code examples over lengthy descriptions
- Use bullet points for lists
- Include command-line examples when relevant

### Git
- Squash commits before merging
- Use conventional commits format
- Always rebase over merge
- Sign commits with GPG

### Testing
- Prefer integration tests over unit tests for APIs
- Use fixtures over mocks when possible
- Test edge cases and error paths

## Frequently Used Patterns

### Error Handling
```typescript
try {
  const result = await operation();
  return { success: true, data: result };
} catch (error) {
  logger.error('Operation failed', { error });
  return { success: false, error: error.message };
}
```

### API Response Format
```typescript
interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
  metadata?: Record<string, unknown>;
}
```

## Notes
- Prefer TypeScript over JavaScript
- Always add `"strict": true` to tsconfig
- Use ESLint + Prettier for formatting
