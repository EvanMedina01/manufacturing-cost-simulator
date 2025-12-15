# Security Policy

## Overview

This project is designed for local development and demonstration purposes. Before deploying to production or sharing publicly, review these security considerations.

## Current Security Status

### What IS Secure
- No hardcoded API keys or tokens
- Environment variables properly configured
- .gitignore prevents committing sensitive files
- CORS configured for local development
- Database credentials are for local Docker only
- No sensitive data in code

### What IS NOT Implemented (MVP)
- User authentication/authorization
- Rate limiting on API endpoints
- Input sanitization (relies on Pydantic validation)
- HTTPS/SSL (local development only)
- API keys for external access
- Audit logging

## Before Deploying to Production

### 1. Environment Variables
- [ ] Generate a strong SECRET_KEY (not the placeholder)
- [ ] Use environment-specific database credentials
- [ ] Set ENVIRONMENT=production
- [ ] Never commit .env files to version control

### 2. Authentication
Consider implementing:
- JWT-based authentication
- Role-based access control (RBAC)
- Session management
- Password hashing with bcrypt

### 3. Database Security
- [ ] Use strong database passwords
- [ ] Restrict database network access
- [ ] Enable SSL for database connections
- [ ] Regular backups
- [ ] Use managed database service in production

### 4. API Security
- [ ] Implement rate limiting
- [ ] Add API key authentication for external access
- [ ] Enable HTTPS only
- [ ] Validate all input data
- [ ] Implement CSRF protection
- [ ] Add request logging

### 5. Frontend Security
- [ ] Use HTTPS only
- [ ] Implement Content Security Policy (CSP)
- [ ] Sanitize user inputs
- [ ] Protect against XSS attacks
- [ ] Use environment variables for API URLs

### 6. Docker Security
- [ ] Use non-root users in containers
- [ ] Scan images for vulnerabilities
- [ ] Use specific version tags (not :latest)
- [ ] Minimize image size
- [ ] Regular security updates

## For GitHub/Public Repository

### Files That Should NEVER Be Committed
- `.env` files (already in .gitignore)
- Database files
- API keys or tokens
- SSL certificates
- User data or backups
- Docker volumes with data

### Safe to Commit
- `.env.example` (template without real values)
- Source code
- Documentation
- Docker configuration files
- Requirements files

## Generating Secure SECRET_KEY

For production, generate a secure secret key:

```python
import secrets
print(secrets.token_urlsafe(32))
```

Or in terminal:
```bash
openssl rand -hex 32
```

## Local Development vs Production

### Local Development (Current Setup)
- Default passwords are OK (postgres/postgres)
- HTTP is acceptable
- No authentication needed
- DEBUG mode enabled

### Production Deployment
- Strong unique passwords required
- HTTPS mandatory
- Authentication required
- DEBUG mode disabled
- Environment variables properly secured

## Reporting Security Issues

If you find a security vulnerability, please:
1. Do NOT open a public issue
2. Contact the repository owner privately
3. Provide details of the vulnerability
4. Allow time for a fix before public disclosure

## Dependencies Security

### Backend Dependencies
- FastAPI: Up to date
- SQLAlchemy: Up to date
- Pydantic: Latest version with validation

### Frontend Dependencies
- React: Version 18 (latest stable)
- No known critical vulnerabilities

### Keeping Dependencies Updated

```bash
# Backend
pip list --outdated

# Frontend
npm outdated
```

## Database Security Notes

The default PostgreSQL setup uses:
- Username: postgres
- Password: postgres
- Port: 5432

**These are only for local development. NEVER use these in production.**

## CORS Configuration

Current CORS allows:
- http://localhost:3000
- http://localhost:5173

For production:
- Update to your actual domain
- Remove localhost origins
- Use HTTPS only

## Recommended Production Architecture

```
[Internet]
    ↓
[Load Balancer / Reverse Proxy (nginx)]
    ↓ HTTPS
[Frontend (Static files on CDN)]
    ↓ HTTPS API calls
[API Gateway with Rate Limiting]
    ↓
[Backend (FastAPI) with Auth]
    ↓ SSL
[Managed PostgreSQL Database]
```

## Checklist Before Going Public

- [ ] All environment variables properly set
- [ ] No hardcoded credentials
- [ ] Strong SECRET_KEY generated
- [ ] Authentication implemented
- [ ] HTTPS enforced
- [ ] Database secured
- [ ] CORS properly configured
- [ ] Rate limiting enabled
- [ ] Error messages don't leak information
- [ ] Logging configured
- [ ] Backups automated
- [ ] Security headers set
- [ ] Dependencies updated
- [ ] Penetration testing completed

## Additional Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/)
- [Docker Security Best Practices](https://docs.docker.com/develop/security-best-practices/)

## License

This security policy is part of the Manufacturing Cost Simulator project and follows the same MIT license.
