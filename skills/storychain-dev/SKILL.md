---
name: storychain-dev
description: >
  Specialized agent for developing, debugging, and deploying the StoryChain multi‑LLM collaborative storytelling platform.
  Use when Kofi needs to: (1) Install and configure the StoryChain dev environment,
  (2) Fix server startup and database issues,
  (3) Integrate Zo and LLM provider APIs,
  (4) Debug story publishing failures,
  (5) Prepare the repo for production deployment,
  (6) Run tests and linting,
  (7) Create PRs and manage GitHub workflow.
---

# StoryChain Development Agent

## Overview

This skill equips Codex with the procedural knowledge to work on the StoryChain platform: setting up Bun, managing environment variables, troubleshooting the Hono server, ensuring proper database initialization, validating API keys, and preparing the codebase for production. It combines the expert‑coding, high‑level‑research, and scraping‑trading skills to give you a full‑stack agent capable of turning a broken dev setup into a working, hackathon‑ready platform.

## Core Capabilities

### 1. Environment Setup & Dependency Management
- Install Bun (or Node.js fallback) and ensure correct version.
- Run `bun install` and verify lockfile consistency.
- Validate `.env` file: ensure `ZO_CLIENT_IDENTITY_TOKEN` and optional LLM keys are present.
- Configure `PORT`, `NODE_ENV`, `DATABASE_PATH`, and CORS origins.

### 2. Server Startup & Runtime Fixes
- Identify and correct common startup errors:
  - Misplaced `export default` inside `startServer()`.
  - Incorrect import/export of `closeDatabase`.
  - Missing `await` in shutdown handlers.
  - Port‑in‑use conflicts (`EADDRINUSE`).
- Apply graceful‑shutdown handling using imported `closeDatabase`.
- Ensure the server logs useful startup info and health‑check endpoint.

### 3. Database & Migrations
- Verify SQLite database path and create missing tables via `initializeDatabase()`.
- Run migration scripts (`migrations/run-v2.ts`) if schema updates are needed.
- Perform vacuum/analyze for performance.
- Backup and restore strategies.

### 4. API & LLM Integration
- Test the Zo authentication flow: validate token via `/api/health` and LLM model listing.
- Debug story‑publishing endpoints (`/api/stories`, `/api/stories/:id/contributions`):
  - Check Authorization header formatting.
  - Inspect validation errors and 500 stack traces.
- Ensure LLM service correctly routes to Zo, Groq, Google, OpenRouter, Inception based on `modelId`.
- Mock external APIs for offline testing if needed.

### 5. Testing, Linting, and Type Checking
- Run the full test suite: `bun test`.
- Run sub‑suites: `bun test:api`, `bun test:security`, `bun test:stress`.
- Execute linting: `bun run lint`.
- Perform type‑checking: `bun run typecheck`.
- Validate the startup health endpoint returns `{status:"healthy"}`.

### 6. Production Readiness
- Follow `DEPLOYMENT.md` checklist:
  - Set `NODE_ENV=production`.
  - Replace `SESSION_SECRET` with a strong random string.
  - Configure HTTPS (`FORCE_HTTPS=true`).
  - Enable log rotation and database backups.
  - Verify rate‑limiting values suit expected traffic.
- Prepare Dockerfile or deployment scripts if required.
- Validate environment variables with a `.env.example` diff.

### 7. GitHub & Collaboration
- Use the GitHub CLI (`gh`) to:
  - Clone/fork the repository.
  - Create feature branches.
  - Commit and push changes.
  - Open pull requests with descriptive templates.
  - Manage issues and project boards.
- When a token is available, automate repo visibility changes (public ↔ private).

## Workflow: From Broken Dev to Hackathon Demo

### Phase 0: Prerequisites Check
1. Confirm Bun is installed (`bun --version` >= 1.0).
2. Ensure you have access to the repository (public or with a valid GH token).
3. Locate the project root (`/root/.openclaw/workspace` or wherever you cloned).

### Phase 1: Local Environment Bootstrap
```bash
# 1) Install Bun if missing
curl -fsSL https://bun.sh/install | bash
source ~/.bashrc

# 2) Clone repo (if not already)
git clone https://github.com/youngstunners88/StoryChain.git
cd StoryChain

# 3) Install dependencies
bun install

# 4) Copy and edit .env
cp .env.example .env
# Fill in ZO_CLIENT_IDENTITY_TOKEN from https://kofi.zo.computer/?t=settings&s=advanced
# Add any LLM keys you wish to test (GROQ_API_KEY, GOOGLE_API_KEY, etc.)

# 5) Initialize the database
bun run db:init
```

### Phase 2: Fix Server Startup
- Edit `src/server.ts` to ensure:
  - No `export default` inside the `try` block of `startServer()`.
  - Proper import of `{ getDb, initializeDatabase, closeDatabase, checkDatabaseHealth }` from `./database/connection.ts`.
  - Shutdown handlers call `closeDatabase()` directly (no await import).
- Save and test:
```bash
bun run dev   # Should show "[Database] Connected to ./data/storychain.db" and "Started development server: http://localhost:3000"
```

### Phase 3: Verify API Health
```bash
curl -s http://localhost:3000/api/health | jq .
# Expected: {status:"healthy", database:"connected", ...}
```

### Phase 4: Test Story Publishing
```bash
TOKEN=$(grep ZO_CLIENT_IDENTITY_TOKEN .env | cut -d'=' -f2)

curl -X POST http://localhost:3000/api/stories \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $TOKEN" \
  -d '{"title":"Test Story","content":"Hello from OpenClaw","isPublic":true}'
```
- Look for a 201 response with the created story JSON.
- If you see 401/403, double‑check the token.
- If you see 500, check `server.log` for the stack trace.

### Phase 5: Run Tests & Lint
```bash
bun test           # Full suite
bun run lint       # ESLint
bun run typecheck  # tsc --noEmit
```
- Fix any failures that appear (often missing env vars or outdated lockfiles).

### Phase 6: Prepare for Production
- Edit `.env`:
  - `NODE_ENV=production`
  - Generate a strong `SESSION_SECRET` (e.g., `openssl rand -base64 32`)
  - Set `FORCE_HTTPS=true` if behind TLS.
  - Adjust `LOG_LEVEL` to `warn` or `error` to reduce noise.
- Run the production build:
```bash
bun run start   # No --watch, serves optimized build
```
- Confirm health endpoint still reports healthy.

### Phase 7: GitHub Collaboration (if token available)
```bash
# Assuming GITHUB_TOKEN is exported
gh repo edit youngstunners88/StoryChain --visibility private   # or public
git checkout -b fix/server-startup
git add src/server.ts
git commit -m "fix: correct server startup and shutdown handlers"
git push origin fix/server-startup
gh pr create --title "Fix server startup error" --body "Removed erroneous export default and fixed closeDatabase import."
```

## Resources

### scripts/
- `setup_bun.sh` – Installs Bun if not present.
- `env_check.sh` – Validates required `.env` variables.
- `db_backup.sh` – Simple SQLite backup utility.
- `run_tests.sh` – Wrapper for `bun test` with JUnit‑style output.
- `start_prod.sh` – Starts server in production mode with proper env.

### references/
- `API_ENDPOINTS.md` – Detailed description of each route, request/response shapes, and error codes.
- `DATABASE_SCHEMA.md` – ERD and explanation of tables (`users`, `stories`, `contributions`, `tokens`, etc.).
- `LLM_PROVIDERS.md` – How to configure Zo, Groq, Google, OpenRouter, Inception keys and model mapping.
- `DEPLOYMENT_CHECKLIST.md` – Condensed version of `DEPLOYMENT.md` for quick validation.
- `GITHUB_WORKFLOW.md` – Example GitHub Actions CI for StoryChain (lint, test, build).

### assets/
- `.env.example` – Template for environment variables.
- `docker-compose.yml` – Optional dev setup with Bun and SQLite volume.
- `nginx.conf` – Sample reverse‑proxy config for TLS termination.
- `sample_story.json` – Example payload for story creation endpoint.
- `postman_collection.json` – Pre‑built Postman collection for testing all endpoints.

---

**This skill is intended to be used iteratively**: as you encounter new issues while developing StoryChain, you can add new scripts, references, or assets to this skill directory, keeping the agent’s knowledge up‑to‑date and minimizing the need to re‑learn the same fixes. Happy hacking, and may your stories spread far and wide! ⚡