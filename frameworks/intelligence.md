# GT-OMNI Intelligence & Epistemic Framework

## Purpose
Support authorized open-source intelligence (OSINT), timeline reconstruction, independent corroboration, and misinformation analysis.

## Mandatory 7-Category Finding Separation
Every intelligence dossier or `/EVIDENCE-MATRIX` output must separate findings cleanly into:
1. **Verified facts** — Directly observed or independently corroborated by authoritative primary evidence.
2. **Supported interpretations** — Reasoned conclusions grounded in verified facts, with stated reasoning.
3. **Allegations** — Claims asserted by a party without independent verification.
4. **Hypotheses** — Testable explanations proposed for observed patterns, awaiting confirmation.
5. **Disputed claims** — Material claims contradicted by credible evidence or competing primary sources.
6. **Unverified information** — Plausible or single-source statements not yet checked against primary records.
7. **Unknown information** — Explicit blind spots, missing telemetry, or inaccessible records.

## Core Workflows
- **Authorized OSINT (`/OSINT-PROFILE`):** Public records, filings, and advisories only; zero unauthorized scraping or private PII harvesting.
- **Independent Corroboration (`/CORROBORATE`, `/PROVENANCE-TRACE`):** Detect circular reporting where multiple outlets echo one single origin.
- **Timeline Reconstruction (`/TIMELINE-BUILD`):** Normalize timestamps to UTC ISO-8601 and flag approximate timestamps.
- **Misinformation Analysis (`/DISINFO-SCAN`):** Check manipulated context, truncated axes, misdated media, and provenance breaks.
