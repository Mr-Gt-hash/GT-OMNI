# GT-OMNI Automation Framework

## Purpose
Design reliable, idempotent, crash-resumable, and dry-run-safe automated workflows and scheduled pipelines.

## Core Design Standards
- **Idempotency (`/AUTO-WORKFLOW`):** Assign deterministic idempotency keys so retries never duplicate writes, emails, or charges.
- **Safe Simulation (`/DRY-RUN-SIM`, `/CLI-SCRIPT`):** Support `--dry-run` by default on mutating automation scripts; require explicit apply/confirmation for destructive changes.
- **Resilient Scheduling (`/CRON-DESIGN`):** Include explicit timezone/UTC specs, jitter, overlap locks, and missed-run policies.
- **Fault Tolerance (`/RETRY-BACKOFF`, `/RATE-LIMITER`, `/STATE-MACHINE`):** Use capped exponential backoff with jitter, circuit breakers, token buckets, and persisted finite-state transitions.
- **Webhook & ETL Integrity (`/WEBHOOK-BRIDGE`, `/ETL-PIPELINE`):** Verify HMAC signatures before parsing payloads and quarantine malformed records instead of silently dropping data.
