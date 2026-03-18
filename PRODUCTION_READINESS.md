# Production Readiness Checklist for OpenClaw Healthcare Swarm

This document outlines the steps needed to transition the current prototype into a secure, ethical, legal, and market-ready system.

## 1. Security Hardening

### 1.1 A2A Message Signing
- Replace simple SHA256+HMAC with asymmetric signatures (Ed25519/RSA).
- Generate key pairs per agent/service; store private keys in a secret manager.
- Include timestamps and nonces; enforce expiry windows.
- Use a library like `cryptography` or `PyNaCl`.

### 1.2 MCP Server Authentication
- Deploy MCP server behind TLS (mutual TLS preferred).
- Require JWT or API key in `Authorization` header.
- Validate token claims (issuer, expiration, scopes: e.g., `ehr:read`, `payer:check`).
- Implement rate limiting (e.g., via `slowapi` or reverse proxy).

### 1.3 EHR Integration
- Replace mock EHR with real FHIR client (e.g., `fhirclient` or direct HTTP to your FHIR endpoint).
- Use OAuth2/SMART on FHIR for authentication.
- Add proper error handling and circuit-breaking.

### 1.4 Staking Contracts
- Deploy the provided simple staking contract to Celo Mainnet (or a permissioned chain if preferred).
- Record the three deployed addresses (or use a single contract with `poolId`).
- Set environment variables to the real addresses:
  ```
  CELO_STAKING_FOLLOWUP=0x...
  CELO_STAKING_WELLBEING=0x...
  CELO_STAKING_CLAIMFREE=0x...
  ```
- Keep the Celo keeper account funded only with test funds during validation; move to production funds after thorough testing on testnet.

### 1.5 Input Validation & Sanitization
- Use Pydantic models for all inbound data (MCP, HTTP, A2A).
- Validate `patient_id` format (UUID or custom pattern), numeric ranges, etc.
- Sanitize any data that could be used in shells or DB queries (though currently none, maintain hygiene).

### 1.6 Data at Rest Encryption
- Encrypt persistent-agent-memory values with Fernet (key stored in secret manager).
- Encrypt audit log files or send to encrypted, write-only storage (e.g., AWS CloudWatch Logs with KMS, syslog over TLS).
- Ensure filesystem permissions are 600 for memory files; run OpenClaw as non-root user.
- Consider using an encrypted database (PostgreSQL with pgcrypto) for state if scaling beyond file‑based.

### 1.6 Secrets Management
- Never commit secrets to git. Use:
  - Docker/K8s secrets,
  - AWS Secrets Manager / Parameter Store,
  - HashiCorp Vault,
  - or .env files excluded from version control (already .gitignored if needed).
- Required secrets:
  - `CELO_PRIVATE_KEY` (keeper account)
  - `STRIPE_API_KEY` (live key after testing)
  - `TWILIO_SID`, `TWILIO_TOKEN`, `TWILIO_FROM`
  - `TEMBOAI_TOKEN`
  - `LIBRETRANSLATE_API_KEY` (if using paid/custom instance)
  - JWT signing keys (if used)
  - Encryption keys for memory/audit

## 2. Legal & Ethical Compliance

### 2.1 HIPAA / PHI Protection
- Ensure all PHI is encrypted at rest and in transit (TLS everywhere).
- Limit PHI collection to the minimum necessary.
- Maintain audit logs of who accessed what and when.
- Have a Business Associate Agreement (BAA) with any third‑party service handling PHI (Twilio, Stripe if they receive health‑related metadata, etc.).
- Implement a process for breach notification and patient rights requests.

### 2.2 Financial Regulations (PCI‑DSS, AML/KYC)
- If processing real card payments, ensure compliance with PCI‑DSS:
  - Use a validated, PCI‑DSS Level 1 service provider (Stripe, Adyen, etc.) and do not store raw card data.
  - Do not log card numbers, CVV, etc.
- For cryptocurrency transactions, follow local AML/KYC regulations; consider using a regulated fiat‑on‑ramp/off‑ramp if needed.

### 2.3 Informed Consent
- Before recording audio or storing transcripts, obtain explicit, recorded consent from the patient (or their legal representative).
- Provide clear opt‑out mechanisms.
- Store consent records immutably (e.g., in the persistent‑agent‑memory with consent version/timestamp).

### 2.4 Ethical AI Use
- If using any ML models for risk scoring, transcription, or translation, evaluate bias and accuracy.
- Provide human‑in‑the‑loop overrides for critical decisions (e.g., payment approvals, risk scoring).
- Document model versions and performance metrics.

## 3. Operational Readiness

### 3.1 Monitoring & Alerting
- Prometheus metrics already exposed via `@time_node`; ensure scraping is enabled.
- Add alerts for:
  - High error rates,
  - MCP server downtime,
  - Failed blockchain transactions,
  - Unusual spikes in payment volume.
- Use Alertmanager or similar to route alerts to on‑call personnel.

### 3.2 Logging & Auditing
- Ensure all access to PHI and financial actions are logged to an immutable, encrypted audit trail.
- Retain logs per jurisdictional requirements (often 6 years for HIPAA).
- Regularly review logs for anomalous activity.

### 3.3 Disaster Recovery & Backups
- Encrypted backups of memory folder and any databases.
- Test restore procedures regularly.
- Have a runbook for failover to a secondary region or provider.

### 3.4 Smoke & Chaos Testing
- Run the full orchestration with real (testnet) blockchain transactions and test API keys.
- Simulate network failures, MCP downtime, and invalid inputs to verify graceful degradation.
- Use chaos engineering tools (e.g., LitmusChaos) in staging.

### 3.5 Version Control & CI/CD
- Tag releases (e.g., `v1.0.0-prod`).
- Use GitHub Actions or GitLab CI to:
  - Run linting, unit tests, and security scans (bandit, safety, trivy).
  - Build and push Docker images to a private registry.
  - Deploy to staging for acceptance testing.
- Enforce pull‑request reviews and mandatory checks.

## 4. Deployment Guidance (Example)

### 4.1 Environment Variables (example .env – **never commit**)
```
# Celo
CELO_RPC_URL=https://forno.celo.org
CELO_CUSD_ADDR=0x874069Fa1Eb16D44d622F2e0Ca25eeA172369bC1
CELO_STAKING_FOLLOWUP=0xYourRealFollowupAddress
CELO_STAKING_WELLBEING=0xYourRealWellbeingAddress
CELO_STAKING_CLAIMFREE=0xYourRealClaimFreeAddress
CELO_PRIVATE_KEY=0xYourKeeperPrivateKey   # funded with real CELO only after testnet validation
STATIC_STAKING_FRACTION=0.05
STAKING_APY=0.02

# Payment Gateways (use live keys after thorough testing)
STRIPE_API_KEY=sk_live_...
TWILIO_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
TWILIO_TOKEN=your_twilio_auth_token
TWILIO_FROM=+15017122661   # your Twilio WhatsApp‑enabled number

# Region Manager (TemboAI)
TEMBOAI_TOKEN=your_temboai_token

# Translation
LIBRETRANSLATE_URL=https://your-private-libretranslate-instance.com/translate
LIBRETRANSLATE_API_KEY=your_key_if_required

# Speech‑to‑Text (faster‑whisper runs locally; no key needed unless using a remote service)
# If using a remote Whisper service, set its URL and key here.

# Secrets for encryption (base64‑encoded Fernet key)
MEMORY_ENCRYPTION_KEY=base64_encoded_32byte_key_here
AUDIT_LOG_ENCRYPTION_KEY=base64_encoded_32byte_key_here

# Misc
OBSIDIAN_VAULT=/path/to/your/obsidian/vault   # if using the optional obsidian logger
```

### 4.2 Docker‑Compose (sketch)
```
version: "3.8"
services:
  orchestrator:
    build: .
    env_file: .env
    volumes:
      - ./memory:/app/memory:ro
      - ./output:/app/output
    restart: unless-stopped
    # Add healthcheck, limits, etc.

  mcp-ehr-server:
    build: ./workspaces/healthcare/protocols
    env_file: .env
    ports:
      - "8001:8001"
    restart: unless-stopped
```

### 4.3 Kubernetes (optional)
- Use Secrets for `.env` contents.
- Use InitContainers to wait for dependencies.
- Use PodSecurityPolicy or OPA/Gatekeeper to enforce least privilege.

## 5. Validation Before Going Live

1. **Testnet Run**
   - Fund the keeper account with tCelo on Alfajores testnet.
   - Use test Stripe keys.
   - Verify end‑to‑end flow: payment → staking → expected yield → quantum‑finance ingest.
   - Confirm that transcripts are generated and stored correctly.
   - Validate that all audit entries are encrypted and immutable.

2. **Security Scan**
   - Run `bandit -r .` and address any high‑severity findings.
   - Run `safety check` or `pip-audit` for vulnerable dependencies.
   - If using Docker, run `trivy image <your-image>`.

3. **Load & Stress Test**
   - Simulate at least 20–50 concurrent orchestrations with varied patient data.
   - Monitor latency, error rates, and resource usage.

4. **Legal Review**
   - Have counsel review data flows, consent forms, and compliance with local regulations (HIPAA, GDPR if applicable, PCI‑DSS, etc.).
   - Obtain any necessary licenses or registrations for money transmission if applicable.

5. **Go‑Live Checklist**
   - [ ] All secrets stored in secret manager, not in .env or code.
   - [ ] TLS enabled everywhere (internal and external).
   - [ ] A2A signatures use asymmetric keys.
   - [ ] MCP server requires valid JWT/mTLS.
   - [ ] EHR service returns real data.
   - [ ] Staking contract addresses are correct and funded.
   - [ ] Memory and audit logs are encrypted at rest.
   - [ ] Monitoring and alerting configured.
   - [ ] Backup and DR procedures tested.
   - [ ] Legal and ethical sign‑off obtained.

## 6. Maintaining the Live System

- Rotate encryption keys and JWT signing keys every 90 days (or per policy).
- Monitor contract balances and submit batch withdrawals for rewards as needed.
- Keep dependencies updated (`pip list --outdated` and test upgrades in staging).
- Review logs weekly for anomalies.
- Conduct quarterly penetration tests and annual HIPAA risk assessments.

---

By following this checklist you can convert the current prototype into a system that is safe, secure, ethical, and legally compliant—ready to be presented to stakeholders, investors, or patients and to begin generating real‑world cashflow.

*Remember: this document is a starting point. The exact implementation details will depend on your chosen cloud provider, jurisdiction, and specific risk tolerance. When in doubt, consult with security, legal, and financial professionals.*