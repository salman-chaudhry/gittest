# Checkpoint Examples

## Example 1: Exploring Caching Strategies

```
Session Start
├── Checkpoint 1: "Before caching implementation"
│   ├── Try Redis caching
│   │   ├── Implement RedisCache class
│   │   ├── Add connection pooling
│   │   └── Run benchmarks: 50ms avg response
│   │
│   └── Rewind to Checkpoint 1
│       ├── Try in-memory caching
│       │   ├── Implement LRU cache
│       │   ├── Add TTL management
│       │   └── Run benchmarks: 5ms avg response
│       │
│       └── Decision: Use in-memory for hot data, Redis for distributed
```

## Example 2: Recovering from Failed Auth Refactor

```
Session Start
├── Checkpoint 1: "Before auth refactor"
│   ├── Refactor JWT → session-based auth
│   ├── Tests failing: 12 failures
│   ├── Realize approach is wrong
│   └── Rewind to Checkpoint 1 (Restore code + conversation)
│       └── Try hybrid approach instead
```

## Example 3: Safe Functional Programming Experiment

```
Session Start
├── Checkpoint 1: "Before FP refactor"
│   ├── Convert class-based service to FP
│   ├── Replace mutations with immutable patterns
│   ├── Tests pass but readability concerns
│   └── Rewind to Checkpoint 1 (Restore code only)
│       └── Keep conversation context, revert code
│           └── Apply selective FP patterns
```

## Example 4: Comparing Database Schemas

```
Session Start
├── Checkpoint 1: "Before schema design"
│   ├── Design A: Normalized (3NF)
│   │   ├── 5 tables, foreign keys
│   │   └── Complex joins but data integrity
│   │
│   └── Rewind to Checkpoint 1
│       ├── Design B: Denormalized
│       │   ├── 2 tables, embedded documents
│       │   └── Simple queries but data duplication
│       │
│       └── Decision: Normalized for core, denormalized for read models
```
