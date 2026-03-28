# API Directory Memory

## API Conventions

### Endpoint Structure
- RESTful naming: `/api/v1/[resource]`
- Use plural nouns for collections
- Nest related resources: `/api/v1/users/:id/posts`

### Request/Response Format
- All responses use JSON
- Include `Content-Type: application/json` header
- Use standard HTTP status codes

### Authentication
- Bearer token in Authorization header
- JWT with 15-minute expiry
- Refresh tokens stored in httpOnly cookies

### Error Format
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Human-readable description",
    "details": [
      {
        "field": "email",
        "message": "Invalid email format"
      }
    ]
  }
}
```

### Validation
- Use Zod for all input validation
- Validate at middleware level
- Return 400 for validation failures

### Rate Limiting
- 100 requests per minute for authenticated users
- 20 requests per minute for unauthenticated
- Return 429 with Retry-After header

### Testing
- Test all endpoints with supertest
- Include happy path + error cases
- Test authentication and authorization
- Test rate limiting behavior
