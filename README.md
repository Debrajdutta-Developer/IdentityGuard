# IdentityGuard
## Identity Security & Access-Decision Platform

IdentityGuard is a defensive identity-security application for evaluating authentication-related events, applying access policy, recording audit evidence, and exploring workload-identity integrations.

The repository contains a FastAPI application, identity and risk evaluation modules, API-key and role-based controls, audit services, backend adapters, documentation, a demo interface, and automated tests. Optional infrastructure integrations must be configured and verified in the target environment; their presence in the codebase does not mean they are active in every deployment.

## Core workflow

```text
Authentication / Identity Event
              |
              v
      Tenant + Identity Context
              |
              v
       Detection / Risk Rules
              |
              v
    Access Decision: allow / step-up / deny
              |
        +-----+------+
        |            |
        v            v
   Security Alert  Audit Record
```

## Capabilities represented in the codebase

- Authentication-event evaluation and identity context handling
- Explicit allow / step-up / deny decision model
- API-key authentication and role-based authorization
- Tenant-aware event, alert, and audit handling
- Risk and detection rules for suspicious identity activity
- Audit ledger and security-event services
- Rate limiting with optional Redis-backed support
- Database backend selection, including PostgreSQL support
- Trusted-host, CORS, and HTTP security configuration
- Optional SPIFFE/SPIRE workload-identity integration points
- X.509 certificate parsing and mTLS-related verification logic
- Automated unit and integration tests

## Repository layout

| Path | Purpose |
|---|---|
| `app/api/` | API routes and request dependencies |
| `app/detection/` | detection rules |
| `app/models/` | event and context models |
| `app/services/` | risk, alert, integration, and audit services |
| `app/` | application configuration, identity, middleware, security |
| `docs/` | API security, threat model, mTLS, SPIFFE/SPIRE, controls |
| `tests/` | automated tests |
| `demo/` | browser demo assets |

## Technology

- Python
- FastAPI
- PostgreSQL adapter and SQLite/local backend support
- Optional Redis rate limiting
- Optional SPIFFE/SPIRE workload identity
- Docker
- pytest and GitHub Actions

## Quick start

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Configure at least one local API key before starting the server. For example, set `IDENTITYGUARD_API_KEYS` in your untracked `.env` file to a unique value in `key:role` format (roles: `admin`, `analyst`, or `viewer`). The application no longer creates a predictable default admin key. Do not reuse example keys or commit `.env`.

Run the development server:

```bash
uvicorn app.main:app --reload
```

Open the local API documentation:

```text
http://127.0.0.1:8000/docs
```

Run tests:

```bash
pytest -q
```

Review `.env.example`, `app/config.py`, and the deployment documentation before configuring a non-local environment. Never commit real API keys, database credentials, Redis URLs, certificates, or private keys.

## Optional infrastructure integrations

For PostgreSQL, Redis, or SPIFFE/SPIRE, follow the relevant configuration and deployment documentation. A configured SPIFFE ID string is not proof of cryptographic workload identity; use a trusted Workload API and validate the certificate chain and trust domain in the deployment environment.

Relevant documentation:

- [API security](docs/api-security.md)
- [Security controls](docs/security-controls.md)
- [Threat model](docs/threat-model.md)
- [mTLS notes](docs/mtls.md)
- [SPIFFE/SPIRE integration](docs/spiffe-spire.md)
- [Enterprise roadmap](docs/enterprise-roadmap.md)

## Security scope and limitations

IdentityGuard is intended for authorized defensive security monitoring, identity-policy experimentation, and engineering research.

This repository is not an independent security certification. Production suitability depends on deployment-specific validation of authentication, authorization, tenant isolation, secrets management, TLS termination, database permissions, observability, backups, and failure handling. Automated tests do not replace an external security review.

## Demo

- [IdentityGuard demo](https://identityguard-p9p1.onrender.com/#top)
- [Demo video](https://drive.google.com/file/d/1l2BZVf-hckZ-asqZmkSYa4SMfrEkUpFi/view?usp=drivesdk)
- [Project presentation](https://drive.google.com/file/d/1hivxB-hCFPiW3rz5w0FaCG0hMrn_BmHD/view?usp=drivesdk)

## Author

**Debraj Dutta — The Ghost**

Cybersecurity · Identity Security · Zero Trust Concepts · Security Automation
