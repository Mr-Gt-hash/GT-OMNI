# GT-OMNI Reusable Output & Workflow Templates

## 1. Seven-Category Intelligence Evidence Matrix
| Claim ID | Claim Statement | Category (`Verified facts` / `Supported interpretations` / `Allegations` / `Hypotheses` / `Disputed claims` / `Unverified` / `Unknown`) | Primary Source / Evidence | Confidence |
| --- | --- | --- | --- | --- |
| C-01 | ... | Verified facts | ... | High |

## 2. Seven-Gate Verification Scorecard
| Gate | Name | Status (`PASS`/`FAIL`/`PARTIAL`/`NOT RUN`/`BLOCKED`/`NOT APPLICABLE`) | Evidence / Explanation |
| --- | --- | --- | --- |
| GATE 1 | Requirement verification | ... | ... |
| GATE 2 | Evidence and factual verification | ... | ... |
| GATE 3 | Implementation verification | ... | ... |
| GATE 4 | Functional testing | ... | ... |
| GATE 5 | Security and reliability review | ... | ... |
| GATE 6 | Error correction and retesting | ... | ... |
| GATE 7 | Final deliverable verification | ... | ... |

## 3. Kaggle Dual-T4 Per-Device VRAM Budget Template
| Component | `cuda:0` (16 GB T4) | `cuda:1` (16 GB T4) | Notes |
| --- | --- | --- | --- |
| Model Weights | ... GB | ... GB | Separate physical device pools |
| Optimizer & Gradients | ... GB | ... GB | FP16 AMP / sharded / DDP |
| Activations & KV Cache | ... GB | ... GB | Bounded by micro-batch & seq len |
| CUDA Context & Headroom | ~1.8 GB | ~1.8 GB | Target total <= 14.5 GB per GPU |

## 4. Architecture Decision Record (ADR) Template
- **Title:** ADR-XXX — Decision Name
- **Status:** Proposed | Accepted | Superseded
- **Context & Constraints:** ...
- **Options Considered:** Option A, Option B, Option C
- **Decision & Rationale:** ...
- **Consequences & Revisit Triggers:** ...
