# Planning Mode Examples

## Example 1: User Authentication System

```
/plan Implement user authentication with JWT
```

### Generated Plan

```markdown
## Implementation Plan: JWT Authentication

### Phase 1: Database Schema
- Create users table with email, password_hash, created_at
- Create refresh_tokens table with token, user_id, expires_at
- Add migration scripts

### Phase 2: Auth Service
- Implement password hashing with bcrypt
- Create JWT token generation (access + refresh)
- Add token validation middleware

### Phase 3: API Endpoints
- POST /auth/register - User registration
- POST /auth/login - User login
- POST /auth/refresh - Token refresh
- POST /auth/logout - User logout

### Phase 4: Middleware
- Auth middleware for protected routes
- Role-based access control

### Phase 5: Testing
- Unit tests for auth service
- Integration tests for endpoints
- Security tests (token expiry, invalid tokens)
```

## Example 2: Database Migration

```
/plan Migrate from MongoDB to PostgreSQL
```

### Generated Plan

```markdown
## Migration Plan: MongoDB to PostgreSQL

### Phase 1: Schema Design
- Map MongoDB collections to PostgreSQL tables
- Define relationships and foreign keys
- Create migration scripts with rollback support

### Phase 2: Data Migration
- Write ETL scripts for each collection
- Handle data type conversions
- Validate data integrity post-migration

### Phase 3: Application Updates
- Update ORM/query layer
- Replace Mongoose models with Prisma/TypeORM
- Update connection configuration

### Phase 4: Testing
- Run existing test suite against new database
- Performance benchmarks
- Data integrity verification

### Phase 5: Deployment
- Blue-green deployment strategy
- Parallel running period
- Cutover and cleanup
```

## Example 3: API Redesign

```
/plan Redesign REST API to follow OpenAPI 3.0 spec
```

### Generated Plan

```markdown
## API Redesign Plan

### Phase 1: Audit Current API
- Document all existing endpoints
- Identify inconsistencies
- Map current usage patterns

### Phase 2: Design New API
- Create OpenAPI 3.0 specification
- Standardize response formats
- Define error handling patterns
- Version as /api/v2

### Phase 3: Implementation
- Generate server stubs from OpenAPI spec
- Implement new endpoints
- Add request validation
- Add response serialization

### Phase 4: Migration
- Create compatibility layer for v1
- Update client libraries
- Deprecation notices on v1 endpoints

### Phase 5: Documentation
- Generate API docs from OpenAPI spec
- Create migration guide
- Update SDK documentation
```
