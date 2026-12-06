# Backend Practical Implementation

A hands-on learning path for building production-grade Python backends with FastAPI. Each phase has its own folder containing small practical projects that apply the topics listed below.

## Roadmap

| Phase | Focus | Topics | Status |
|-------|-------|--------|--------|
| 1 | HTTP, REST and FastAPI Fundamentals | 13 | In progress |
| 2 | Pydantic v2 and Data Validation | 13 | Not started |
| 3 | Dependency Injection and Application Architecture | 12 | Not started |
| 4 | PostgreSQL, SQLAlchemy and Alembic | 14 | Not started |
| 5 | Authentication, Authorization and Security | 17 | Not started |
| 6 | Async Programming and Concurrency | 14 | Not started |
| 7 | Testing, Debugging and Maintenance | 16 | Not started |
| 8 | API Performance and Optimization | 15 | Not started |
| 9 | Production Application Engineering | 16 | Not started |

## Projects

### Phase 1
- [phase-1/Employee-Director-API](phase-1/Employee-Director-API): Employee/Director REST API.
- [phase-1/fastapi-request-lifecycle](phase-1/fastapi-request-lifecycle): FastAPI request processing lifecycle.

## Topics

### Phase 1: HTTP, REST and FastAPI Fundamentals (13)
1.1 HTTP request-response lifecycle · 1.2 REST principles and resource design · 1.3 ASGI and Uvicorn · 1.4 FastAPI application initialization · 1.5 Route decorators and HTTP methods · 1.6 Path and query parameters · 1.7 Request bodies and headers · 1.8 Cookies · 1.9 Status codes · 1.10 Response models · 1.11 HTTPException · 1.12 Automatic OpenAPI documentation · 1.13 FastAPI request processing lifecycle

### Phase 2: Pydantic v2 and Data Validation (13)
2.1 BaseModel · 2.2 Field constraints · 2.3 Type annotations · 2.4 Nested models · 2.5 Optional fields and defaults · 2.6 Field validators · 2.7 Model validators · 2.8 Serialization · 2.9 model_dump and model_validate · 2.10 Request and response schemas · 2.11 Validation errors · 2.12 Custom validation · 2.13 Schema design decisions

### Phase 3: Dependency Injection and Application Architecture (12)
3.1 Depends() · 3.2 Dependency resolution · 3.3 Dependency caching and scopes · 3.4 Nested dependencies · 3.5 yield dependencies · 3.6 APIRouter · 3.7 Modular project structure · 3.8 Service layer · 3.9 Data access patterns · 3.10 Configuration management · 3.11 Dependency overrides for testing · 3.12 Application lifespan

### Phase 4: PostgreSQL, SQLAlchemy and Alembic (14)
4.1 Database connections · 4.2 SQLAlchemy 2.x models · 4.3 Sessions and session lifecycle · 4.4 CRUD operations · 4.5 Relationships · 4.6 Transactions · 4.7 Commit, rollback and refresh · 4.8 Database constraints · 4.9 Eager and lazy loading · 4.10 N+1 query problems · 4.11 Migrations with Alembic · 4.12 Connection pooling · 4.13 Async versus sync database access · 4.14 Query performance and indexing

### Phase 5: Authentication, Authorization and Security (17)
5.1 Password hashing · 5.2 Authentication versus authorization · 5.3 OAuth2 concepts · 5.4 JWT access tokens · 5.5 Token verification and expiration · 5.6 Refresh token considerations · 5.7 Current-user dependencies · 5.8 Role-based access control (RBAC) · 5.9 Resource ownership · 5.10 Object-level authorization · 5.11 CORS · 5.12 Security headers · 5.13 Rate limiting · 5.14 Secret management · 5.15 SQL injection prevention · 5.16 Input validation · 5.17 Common API security vulnerabilities

### Phase 6: Async Programming and Concurrency (14)
6.1 Synchronous versus asynchronous execution · 6.2 Python event loop · 6.3 async/await · 6.4 Blocking versus non-blocking I/O · 6.5 def versus async def in FastAPI · 6.6 Async HTTP clients · 6.7 Timeouts · 6.8 Task cancellation · 6.9 Concurrent external API calls · 6.10 BackgroundTasks · 6.11 CPU-bound versus I/O-bound work · 6.12 Race conditions · 6.13 Worker processes · 6.14 When task queues are appropriate

### Phase 7: Testing, Debugging and Maintenance (16)
7.1 pytest fundamentals · 7.2 TestClient and HTTPX · 7.3 Unit testing · 7.4 API integration testing · 7.5 Fixtures · 7.6 Dependency overrides · 7.7 Test databases · 7.8 Transaction isolation in tests · 7.9 Mocking external services · 7.10 Authentication testing · 7.11 Negative and edge-case tests · 7.12 Regression testing · 7.13 Logging and stack traces · 7.14 Debugging exceptions · 7.15 Code review · 7.16 Refactoring existing features

### Phase 8: API Performance and Optimization (15)
8.1 Request latency · 8.2 p50 and p95 response times · 8.3 Throughput · 8.4 Database query optimization · 8.5 Indexing · 8.6 Pagination · 8.7 Filtering and sorting · 8.8 Caching with Redis · 8.9 N+1 problems · 8.10 Connection pooling · 8.11 Profiling · 8.12 Response serialization overhead · 8.13 Performance testing · 8.14 Load testing · 8.15 Resource utilization

### Phase 9: Production Application Engineering (16)
9.1 Environment variables · 9.2 pydantic-settings · 9.3 Development versus production configuration · 9.4 Structured logging · 9.5 Exception handling · 9.6 Health and readiness checks · 9.7 Application lifespan · 9.8 Graceful shutdown · 9.9 Docker fundamentals · 9.10 Deployment configuration · 9.11 Reverse proxies and HTTPS concepts · 9.12 CI/CD basics · 9.13 Monitoring · 9.14 Observability · 9.15 Reliability · 9.16 Operational documentation
