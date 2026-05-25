# Security Model

## Security Goals

- Protect tenant data
- Prevent cross-tenant access
- Enforce role-based access
- Avoid accidental exposure of PII
- Log security-sensitive actions
- Keep secrets outside source control

## RBAC

Roles:

- Owner
- Admin
- Advisor
- Analyst
- Viewer

Permissions:

- `lead:read`
- `lead:write`
- `analytics:read`
- `workflow:admin`
- `user:admin`

## OWASP API Security Considerations

The design explicitly considers:

- Broken Object Level Authorization
- Broken Authentication
- Broken Object Property Level Authorization
- Unrestricted Resource Consumption
- Broken Function Level Authorization
- Server-Side Request Forgery
- Security Misconfiguration

## Production Controls

- JWT validation
- Tenant claim validation
- Row-level security in PostgreSQL
- API rate limiting
- Request body validation
- Audit logs
- Secrets Manager or SSM Parameter Store
- Encryption in transit and at rest
