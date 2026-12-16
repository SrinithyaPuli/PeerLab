# PeerLab — Project Progress

## 1. Product Overview

PeerLab is an inter-college student collaboration platform where students can discover projects, find teammates, collaborate through dedicated workspaces, and track peer-verified individual contributions.

**Core principle:** PeerLab supports the complete project journey — from discovery and team formation to collaboration and completion.

Students will use external development tools such as VS Code and GitHub. PeerLab coordinates the collaboration process.

## 2. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Styling | Tailwind CSS |
| Build tool | Vite |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Authentication | JWT |
| Migrations | Alembic |
| Testing | Pytest, HTTPX |
| Version control | Git, GitHub |

## 3. Development Priorities

### Tier 1 — Core Product
- Authentication and student profiles
- Project creation and management
- Project discovery and filtering
- Applications and application management
- Team management
- Task management

### Tier 2 — Collaboration
- Project group chat (initially polling-based)
- Resource sharing through external URLs
- Progress updates
- Contribution records and peer reviews
- In-app notifications

### Tier 3 — Advanced Features
- Explainable student-project matching
- Shareable contribution portfolio
- Moderation and reporting
- Advanced privacy and account settings

## 4. Important Product Decisions

- Skills will use normalised tags instead of unrestricted free text.
- Matching will begin with filtering and later introduce explainable scoring.
- Chat will initially use polling; WebSockets can be considered later.
- No integrated code editor in the first version.
- No direct messages outside project workspaces.
- No file hosting; resources will use external links.
- GitHub contribution evidence will initially be added manually.
- Email and push notifications are not part of the initial MVP.

## 5. Contribution Verification Rules

- Team size 1: contributions remain self-reported.
- Team size 2: each member's contribution is reviewed by the other member.
- Team size 3 or more:
  - Creator's contribution requires at least two non-creator confirmations.
  - Other members require creator confirmation and at least one additional teammate confirmation.
- Contributors cannot confirm their own contributions.
- Disputed contributions remain under review.
- Peer confirmation represents teammate acknowledgement, not independent proof.

## 6. Database and Business Rules

- A project creator counts toward the maximum team size.
- Only active team members count toward capacity.
- Accepted applications create team membership.
- Prevent duplicate active memberships.
- Only one pending application per applicant per project.
- Applications can be withdrawn while pending.
- Filled roles stop accepting applications.
- Full projects stop accepting applications.
- Project lifecycle: open, in_progress, completed, cancelled.
- Preserve contribution and project history after completion.

## 7. Security Principles

- Store password hashes, never plaintext passwords.
- Keep secrets in local `.env` files.
- Never commit `.env` or `.venv/`.
- Validate permissions in the backend.
- Use database constraints for important relational invariants.
- Review files before pushing to the public GitHub repository.

## 8. Current Implementation Status

### Completed
- [x] GitHub repository created and cloned.
- [x] React + Vite frontend initialised.
- [x] Tailwind CSS installed and configured.
- [x] Python virtual environment created.
- [x] FastAPI and backend dependencies installed.
- [x] Backend package structure created.
- [x] Initial FastAPI application created.
- [x] Root and health-check endpoints working.
- [x] FastAPI interactive documentation tested.
- [x] Root `.gitignore` created.
- [x] Backend `.env.example` created.
- [x] Backend `requirements.txt` generated.

### Pending
- [ ] PostgreSQL database setup and connection.
- [ ] SQLAlchemy base and database session.
- [ ] Initial database models.
- [ ] Alembic migrations.
- [ ] Authentication.
- [ ] Student profiles.
- [ ] Project management.
- [ ] Discovery and applications.
- [ ] Team collaboration features.
- [ ] Testing and deployment.
- [ ] First reviewed Git commit and push.

## 9. Development Principles

1. Keep frontend, backend, database and business logic responsibilities separate.
2. Never trust frontend-only permission checks.
3. Prefer clear, maintainable implementations over unnecessary complexity.
4. Test normal cases, edge cases and invalid inputs.
5. Keep documentation and implementation status updated.
6. Do not mark features complete until they are implemented and tested.

## 10. Current Stage

**Stage:** Initial project setup completed.

**Next milestone:** PostgreSQL setup, database architecture and initial models.
