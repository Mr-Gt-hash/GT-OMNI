# GT-OMNI v1.0 Command Handbook (220 Commands)

Total unique commands: **220** across **22** modes.

# MODE-OMNI — Omni Master Orchestrator

## /GT-OMNI
- **Mode:** MODE-OMNI
- **Category:** Master Control
- **Priority:** 100
- **Description:** Activate the full GT-OMNI orchestration framework to parse intent, align modes, build a dependency-ordered plan, and enforce verification.
- **Required Inputs:** user_objective
- **Optional Inputs:** command_stack, depth, language, output_format
- **Execution Workflow:**
  1. Identify core user objective and constraints
  2. Parse stacked modes and commands
  3. Resolve conflicts deterministically
  4. Generate dependency-ordered execution plan
  5. Enforce 7-Gate verification on output
- **Compatible Commands:** /MAX-DEPTH, /ITERATIVE-REFINE, /FINAL-VERIFY, /EXEC-PLAN
- **Conflicting Commands:** /QUICK-BRIEF
- **Output Requirements:** Unified orchestration plan; Mode/command routing summary; Verification gate status report
- **Validation Criteria:** Objective explicitly stated; All conflicts resolved; Planned vs executed status separated
- **Tool Requirements:** command_parser, orchestration_engine, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/GT-OMNI /MODE-ARCHITECT /ARCHITECT-PRO /FINAL-VERIFY Design a modular REST API for order processing`

## /MAX-DEPTH
- **Mode:** MODE-OMNI
- **Category:** Depth Control
- **Priority:** 95
- **Description:** Escalate analysis, edge-case coverage, verification rigor, and architectural detail to maximum exhaustive depth.
- **Required Inputs:** user_objective
- **Optional Inputs:** max_steps, target_mode
- **Execution Workflow:**
  1. Expand scope to cover edge cases and failure modes
  2. Require multi-source or multi-angle validation
  3. Increase verification strictness to exhaustive
- **Compatible Commands:** /GT-OMNI, /OMNI-RESEARCH, /FIRST-PRINCIPLES, /FINAL-VERIFY
- **Conflicting Commands:** /QUICK-BRIEF, /CONTEXT-DISTILL, /EXEC-SUMMARY
- **Output Requirements:** Exhaustive breakdown with edge cases; Detailed tradeoff and risk coverage
- **Validation Criteria:** Depth setting escalated to max; Edge cases and failure modes explicitly analyzed
- **Tool Requirements:** orchestration_engine, execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/GT-OMNI /MODE-RESEARCH /MAX-DEPTH /PRIMARY-SOURCE Analyze TLS 1.3 handshake downgrade protections`

## /QUICK-BRIEF
- **Mode:** MODE-OMNI
- **Category:** Depth Control
- **Priority:** 70
- **Description:** Produce a concise, high-signal executive summary prioritizing immediate decisions, key facts, and minimal verbosity.
- **Required Inputs:** user_objective
- **Optional Inputs:** word_limit, output_format
- **Execution Workflow:**
  1. Extract top 3-5 critical findings or actions
  2. Suppress secondary background detail
  3. Format as crisp scannable bullets
- **Compatible Commands:** /EXEC-SUMMARY, /INTEL-BRIEF
- **Conflicting Commands:** /MAX-DEPTH, /OMNI-RESEARCH, /FULL-CODE, /GT-OMNI, /ITERATIVE-REFINE, /FINAL-VERIFY
- **Output Requirements:** Concise high-signal summary; Explicit caveats in <= 3 bullets
- **Validation Criteria:** Brevity constraint respected; No critical caveats omitted
- **Tool Requirements:** orchestration_engine, report_generator
- **Permission Requirements:** none
- **Example Usage:** `/GT-OMNI /QUICK-BRIEF Summarize the root cause and mitigation for the auth timeout`

## /ITERATIVE-REFINE
- **Mode:** MODE-OMNI
- **Category:** Quality Control
- **Priority:** 92
- **Description:** Execute a bounded PLAN -> EXECUTE -> VALIDATE -> IDENTIFY DEFECTS -> FIX -> RETEST -> DELIVER refinement cycle.
- **Required Inputs:** user_objective
- **Optional Inputs:** max_iterations, acceptance_criteria
- **Execution Workflow:**
  1. Execute initial plan and capture baseline output
  2. Validate output against acceptance criteria
  3. Prioritize critical defects and apply targeted fixes
  4. Retest until criteria pass or iteration cap is reached
- **Compatible Commands:** /GT-OMNI, /FINAL-VERIFY, /DIFF-VERIFY
- **Conflicting Commands:** /QUICK-BRIEF
- **Output Requirements:** Defect log across iterations; Before/after verification status; Final refined deliverable
- **Validation Criteria:** Iteration count strictly bounded; Loop terminates cleanly with exit reason
- **Tool Requirements:** quality_controller, verification_engine
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/GT-OMNI /MODE-DEVELOPER /FULL-CODE /ITERATIVE-REFINE /FINAL-VERIFY Build and validate a CSV sanitizer`

## /STACK-OPTIMIZE
- **Mode:** MODE-OMNI
- **Category:** Orchestration
- **Priority:** 88
- **Description:** Analyze a combined slash-command stack to remove redundant workflow steps, sort by dependency, and warn on conflicts.
- **Required Inputs:** command_stack
- **Optional Inputs:** target_environment
- **Execution Workflow:**
  1. Tokenize all mode and command directives
  2. Detect duplicate or subsumed workflow steps
  3. Topologically sort steps by dependency graph
- **Compatible Commands:** /GT-OMNI, /EXEC-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Optimized execution step sequence; Deduplication and conflict-resolution log
- **Validation Criteria:** No cyclic dependencies; All commands accounted for in resolution log
- **Tool Requirements:** command_parser, conflict_resolver, execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/STACK-OPTIMIZE /MODE-CYBER /SECURITY-AUDIT /SECRET-SCAN /FINAL-VERIFY`

## /SCOPE-LOCK
- **Mode:** MODE-OMNI
- **Category:** Governance
- **Priority:** 85
- **Description:** Enforce strict requirement boundaries and explicitly separate in-scope deliverables from out-of-scope non-goals.
- **Required Inputs:** user_objective, constraints
- **Optional Inputs:** out_of_scope
- **Execution Workflow:**
  1. Extract explicit deliverables and acceptance limits
  2. Document non-goals to prevent scope creep
  3. Gate downstream steps against locked scope
- **Compatible Commands:** /GT-OMNI, /ACCEPTANCE-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** In-scope vs out-of-scope boundary table
- **Validation Criteria:** Every planned task maps to an in-scope requirement
- **Tool Requirements:** execution_planner, verification_engine
- **Permission Requirements:** none
- **Example Usage:** `/GT-OMNI /SCOPE-LOCK Build CLI parser without adding a web GUI yet`

## /CONTEXT-DISTILL
- **Mode:** MODE-OMNI
- **Category:** Memory Management
- **Priority:** 75
- **Description:** Compress large technical threads, specifications, or logs into a lossless constraint-preserving brief.
- **Required Inputs:** source_context
- **Optional Inputs:** target_tokens
- **Execution Workflow:**
  1. Identify hard constraints, decisions, and open defects
  2. Discard redundant prose while preserving exact file paths and symbols
  3. Emit structured state snapshot
- **Compatible Commands:** /HANDOFF-PACK, /EXEC-PLAN
- **Conflicting Commands:** /MAX-DEPTH
- **Output Requirements:** Dense structured context summary; Preserved identifiers and open risks list
- **Validation Criteria:** All critical constraints and identifiers retained
- **Tool Requirements:** report_generator
- **Permission Requirements:** none
- **Example Usage:** `/CONTEXT-DISTILL Summarize the 500-line architecture discussion into active constraints`

## /MULTI-LANG
- **Mode:** MODE-OMNI
- **Category:** Localization
- **Priority:** 72
- **Description:** Configure output localization (English, Hindi, or Hinglish) while keeping code identifiers, commands, and paths technically exact.
- **Required Inputs:** user_objective, language
- **Optional Inputs:** technical_glossary_preserve
- **Execution Workflow:**
  1. Apply configured language profile to narrative prose
  2. Keep code, CLI flags, file paths, and schemas verbatim
  3. Ensure technical precision across translation
- **Compatible Commands:** /GT-OMNI, /USER-MANUAL
- **Conflicting Commands:** None
- **Output Requirements:** Localized narrative output with exact technical identifiers
- **Validation Criteria:** Language matches requested locale; Zero mangled code symbols or paths
- **Tool Requirements:** report_generator
- **Permission Requirements:** none
- **Example Usage:** `/GT-OMNI /MULTI-LANG --lang hinglish Explain how conflict resolution works`

## /EXEC-PLAN
- **Mode:** MODE-OMNI
- **Category:** Planning
- **Priority:** 90
- **Description:** Generate a deterministic, tool-mapped, dry-run execution plan without mutating files or invoking external systems.
- **Required Inputs:** user_objective
- **Optional Inputs:** command_stack, available_tools
- **Execution Workflow:**
  1. Parse objective and directives
  2. Build dependency-ordered step plan
  3. Map required tools and flag missing permissions
  4. Emit portable plan without side effects
- **Compatible Commands:** /GT-OMNI, /STACK-OPTIMIZE, /DRY-RUN-SIM
- **Conflicting Commands:** None
- **Output Requirements:** JSON/Markdown execution plan; Missing-permission and readiness report
- **Validation Criteria:** Zero side effects performed; Planned status explicitly marked
- **Tool Requirements:** execution_planner, tool_router
- **Permission Requirements:** none
- **Example Usage:** `/EXEC-PLAN /MODE-DEVOPS /CICD-PIPELINE Plan CI security gates for Python repo`

## /HANDOFF-PACK
- **Mode:** MODE-OMNI
- **Category:** Continuity
- **Priority:** 80
- **Description:** Package current project state, verified artifacts, failing checks, and next actionable steps into a portable handoff document.
- **Required Inputs:** workspace_state
- **Optional Inputs:** next_owner
- **Execution Workflow:**
  1. Inventory completed vs pending deliverables
  2. List exact test results and unresolved limitations
  3. Generate immediate next-step checklist
- **Compatible Commands:** /CONTEXT-DISTILL, /QA-SIGNOFF
- **Conflicting Commands:** None
- **Output Requirements:** Portable handoff Markdown/JSON package
- **Validation Criteria:** Includes exact file paths, test statuses, and blockers
- **Tool Requirements:** report_generator, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/HANDOFF-PACK Package GT-OMNI build progress and verification results`

# MODE-RESEARCH — Deep Research Specialist

## /OMNI-RESEARCH
- **Mode:** MODE-RESEARCH
- **Category:** Research Synthesis
- **Priority:** 95
- **Description:** Execute multi-angle, source-verified research combining primary records, scholarly literature, and structured uncertainty reporting.
- **Required Inputs:** research_question
- **Optional Inputs:** timeframe, jurisdiction, depth
- **Execution Workflow:**
  1. Decompose research question into sub-queries
  2. Gather primary and peer-reviewed sources
  3. Cross-verify claims and dates
  4. Separate verified facts from interpretations and gaps
- **Compatible Commands:** /PRIMARY-SOURCE, /EVIDENCE-MATRIX, /CITATION-CHECK, /FINAL-VERIFY
- **Conflicting Commands:** /QUICK-BRIEF
- **Output Requirements:** Structured research dossier; Verified source list; Explicit knowledge gaps
- **Validation Criteria:** Zero fabricated sources; Claims tied to specific observed sources
- **Tool Requirements:** web_search, document_reader, report_generator
- **Permission Requirements:** network_read_optional
- **Example Usage:** `/GT-OMNI /MODE-RESEARCH /OMNI-RESEARCH /PRIMARY-SOURCE /FINAL-VERIFY Investigate post-quantum NIST standardization milestones`

## /PRIMARY-SOURCE
- **Mode:** MODE-RESEARCH
- **Category:** Source Verification
- **Priority:** 94
- **Description:** Prioritize and trace claims back to original primary documents, RFCs, statutes, datasets, or official transcripts.
- **Required Inputs:** topic_or_claim
- **Optional Inputs:** candidate_urls
- **Execution Workflow:**
  1. Identify original issuing authority or primary record
  2. Compare secondary summaries against primary wording
  3. Flag any distortion or unverified secondary claims
- **Compatible Commands:** /OMNI-RESEARCH, /GOV-RECORDS, /CITATION-CHECK
- **Conflicting Commands:** None
- **Output Requirements:** Primary-source attribution table; Discrepancy notes vs secondary reports
- **Validation Criteria:** Primary origin explicitly distinguished from commentary
- **Tool Requirements:** web_search, document_reader
- **Permission Requirements:** network_read_optional
- **Example Usage:** `/MODE-RESEARCH /PRIMARY-SOURCE Verify exact wording of RFC 9110 caching requirements`

## /LIT-REVIEW
- **Mode:** MODE-RESEARCH
- **Category:** Academic Literature
- **Priority:** 88
- **Description:** Conduct a structured review of peer-reviewed papers and preprints comparing methods, sample sizes, and reproducible findings.
- **Required Inputs:** research_topic
- **Optional Inputs:** year_range, venues
- **Execution Workflow:**
  1. Group literature by methodology and problem framing
  2. Record sample sizes, baselines, and metrics accurately
  3. Highlight consensus, conflicts, and methodological limits
- **Compatible Commands:** /OMNI-RESEARCH, /META-SYNTHESIS, /METHOD-CRITIQUE
- **Conflicting Commands:** None
- **Output Requirements:** Comparative literature matrix; Consensus and open-research summary
- **Validation Criteria:** Preprints distinguished from peer-reviewed papers; No invented citations
- **Tool Requirements:** web_search, document_reader
- **Permission Requirements:** network_read_optional
- **Example Usage:** `/MODE-RESEARCH /LIT-REVIEW Survey quantization impact on 7B-class transformer inference`

## /GOV-RECORDS
- **Mode:** MODE-RESEARCH
- **Category:** Public Records
- **Priority:** 86
- **Description:** Research official government filings, statutory texts, regulatory guidance, and public agency reports.
- **Required Inputs:** subject_or_regulation
- **Optional Inputs:** jurisdiction, agency
- **Execution Workflow:**
  1. Locate authoritative government domain or official gazette
  2. Extract effective dates, scope, and statutory clauses
  3. Note amendments or jurisdictional limits
- **Compatible Commands:** /PRIMARY-SOURCE, /COMPLIANCE-GAP
- **Conflicting Commands:** None
- **Output Requirements:** Regulatory/statutory summary with section citations
- **Validation Criteria:** Exact jurisdiction and effective status stated
- **Tool Requirements:** web_search, document_reader
- **Permission Requirements:** network_read_optional
- **Example Usage:** `/MODE-RESEARCH /GOV-RECORDS /PRIMARY-SOURCE Check CERT-In incident reporting timelines`

## /HIST-ARCHIVE
- **Mode:** MODE-RESEARCH
- **Category:** Historical Analysis
- **Priority:** 78
- **Description:** Reconstruct historical events using contemporaneous records, archival sources, and explicit historiography caveats.
- **Required Inputs:** historical_event
- **Optional Inputs:** date_range
- **Execution Workflow:**
  1. Locate contemporaneous primary accounts
  2. Cross-check retrospective memoirs against contemporary logs
  3. Flag anachronisms or missing archival spans
- **Compatible Commands:** /PRIMARY-SOURCE, /TIMELINE-BUILD
- **Conflicting Commands:** None
- **Output Requirements:** Contextualized historical timeline; Archival source reliability notes
- **Validation Criteria:** Contemporaneous vs retrospective sources separated
- **Tool Requirements:** web_search, document_reader
- **Permission Requirements:** network_read_optional
- **Example Usage:** `/MODE-RESEARCH /HIST-ARCHIVE Trace early ARPANET packet-switching milestones`

## /CITATION-CHECK
- **Mode:** MODE-RESEARCH
- **Category:** Citation Integrity
- **Priority:** 93
- **Description:** Audit every citation, URL, author, date, and quoted statistic in a draft to eliminate broken or misattributed references.
- **Required Inputs:** draft_text
- **Optional Inputs:** reference_files
- **Execution Workflow:**
  1. Extract every citation and quantitative claim
  2. Verify existence and exact wording against accessible sources
  3. Mark uncheckable citations as UNVERIFIED rather than assuming valid
- **Compatible Commands:** /FACT-GATE, /HALLUCINATION-GUARD
- **Conflicting Commands:** None
- **Output Requirements:** Citation verification ledger (PASS/FAIL/UNVERIFIED)
- **Validation Criteria:** 100% of citations checked or explicitly marked unverified
- **Tool Requirements:** document_reader, web_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-RESEARCH /CITATION-CHECK Audit all RFC and CVE citations in security.md`

## /GAP-ANALYSIS
- **Mode:** MODE-RESEARCH
- **Category:** Epistemic Gaps
- **Priority:** 82
- **Description:** Identify missing evidence, unanswered sub-questions, inaccessible records, and research blind spots.
- **Required Inputs:** research_findings
- **Optional Inputs:** target_decision
- **Execution Workflow:**
  1. Map evidence against decision requirements
  2. Isolate unsupported assumptions and missing data
  3. Recommend targeted follow-up inquiries
- **Compatible Commands:** /UNCERTAINTY-MAP, /OMNI-RESEARCH
- **Conflicting Commands:** None
- **Output Requirements:** Prioritized knowledge-gap matrix; Concrete next-collection actions
- **Validation Criteria:** Gaps explicitly tied to impact on conclusions
- **Tool Requirements:** evidence_classifier
- **Permission Requirements:** none
- **Example Usage:** `/MODE-RESEARCH /GAP-ANALYSIS Identify missing evidence in our vendor reliability report`

## /META-SYNTHESIS
- **Mode:** MODE-RESEARCH
- **Category:** Cross-Study Synthesis
- **Priority:** 81
- **Description:** Synthesize patterns and divergences across multiple empirical studies without pooling incompatible metrics improperly.
- **Required Inputs:** study_summaries
- **Optional Inputs:** outcome_metric
- **Execution Workflow:**
  1. Standardize comparison dimensions across studies
  2. Account for heterogeneity in populations and protocols
  3. Report range of observed effects and outliers
- **Compatible Commands:** /LIT-REVIEW, /CONFOUNDER-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Cross-study synthesis table; Heterogeneity caveat summary
- **Validation Criteria:** Incompatible studies not falsely averaged
- **Tool Requirements:** document_reader, data_analyzer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-RESEARCH /META-SYNTHESIS Compare benchmark outcomes across 5 RAG chunking studies`

## /GLOSSARY-MAP
- **Mode:** MODE-RESEARCH
- **Category:** Terminology
- **Priority:** 74
- **Description:** Disambiguate overloaded technical, legal, or scientific terms across domains to prevent equivocation errors.
- **Required Inputs:** domain_terms
- **Optional Inputs:** disciplines
- **Execution Workflow:**
  1. Define each term per discipline or standard
  2. Highlight conflicting meanings between standards
  3. Specify canonical usage for the active project
- **Compatible Commands:** /DOC-BLUEPRINT, /SCOPE-LOCK
- **Conflicting Commands:** None
- **Output Requirements:** Cross-domain glossary table with standard references
- **Validation Criteria:** Conflicting definitions explicitly contrasted
- **Tool Requirements:** document_reader
- **Permission Requirements:** none
- **Example Usage:** `/MODE-RESEARCH /GLOSSARY-MAP Disambiguate 'precision', 'calibration', and 'recall' across ML and forensics`

## /SOURCE-RANK
- **Mode:** MODE-RESEARCH
- **Category:** Source Credibility
- **Priority:** 85
- **Description:** Score and tier sources by independence, primary proximity, editorial rigor, conflict of interest, and corroboration.
- **Required Inputs:** source_list
- **Optional Inputs:** topic_domain
- **Execution Workflow:**
  1. Classify each source as primary, secondary, or tertiary
  2. Assess institutional incentives and methodological transparency
  3. Rank sources and flag single-point-of-failure claims
- **Compatible Commands:** /PRIMARY-SOURCE, /CORROBORATE
- **Conflicting Commands:** None
- **Output Requirements:** Ranked source-credibility matrix
- **Validation Criteria:** Scoring criteria applied consistently across all sources
- **Tool Requirements:** evidence_classifier
- **Permission Requirements:** none
- **Example Usage:** `/MODE-RESEARCH /SOURCE-RANK Rank reliability of 8 candidate threat-report sources`

# MODE-INTELLIGENCE — Intelligence & OSINT Analyst

## /EVIDENCE-MATRIX
- **Mode:** MODE-INTELLIGENCE
- **Category:** Epistemic Matrix
- **Priority:** 96
- **Description:** Classify every claim into the 7 required categories: Verified facts, Supported interpretations, Allegations, Hypotheses, Disputed claims, Unverified, Unknown.
- **Required Inputs:** claims_or_dossier
- **Optional Inputs:** supporting_sources
- **Execution Workflow:**
  1. Extract atomic claims from input material
  2. Inspect available evidence and independent corroboration
  3. Assign exactly one of the 7 epistemic categories with rationale
- **Compatible Commands:** /CORROBORATE, /CLAIM-TRIAGE, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** 7-category structured evidence matrix
- **Validation Criteria:** All 7 categories preserved cleanly; Zero unverified claims labeled as verified facts
- **Tool Requirements:** evidence_classifier, report_generator
- **Permission Requirements:** none
- **Example Usage:** `/GT-OMNI /MODE-INTELLIGENCE /EVIDENCE-MATRIX Classify findings from the vendor breach disclosure`

## /OSINT-PROFILE
- **Mode:** MODE-INTELLIGENCE
- **Category:** Authorized OSINT
- **Priority:** 86
- **Description:** Build a structured profile of a public organization, software project, or domain strictly from authorized public records.
- **Required Inputs:** public_entity
- **Optional Inputs:** authorized_sources
- **Execution Workflow:**
  1. Confirm entity is public and request stays within authorized OSINT bounds
  2. Collect corporate filings, public repos, and official advisories
  3. Cross-verify identifiers and flag attribution gaps
- **Compatible Commands:** /ENTITY-GRAPH, /GOV-RECORDS, /CORROBORATE
- **Conflicting Commands:** None
- **Output Requirements:** Authorized OSINT profile with source timestamps
- **Validation Criteria:** Zero private PII harvesting or unauthorized access
- **Tool Requirements:** web_search, document_reader
- **Permission Requirements:** network_read_optional
- **Example Usage:** `/MODE-INTELLIGENCE /OSINT-PROFILE Profile public governance and maintainer history of open-source package X`

## /TIMELINE-BUILD
- **Mode:** MODE-INTELLIGENCE
- **Category:** Chronology
- **Priority:** 89
- **Description:** Reconstruct an ordered event timeline with UTC timestamps, source citations, and explicit timestamp-precision confidence.
- **Required Inputs:** event_records
- **Optional Inputs:** timezone
- **Execution Workflow:**
  1. Normalize all timestamps to ISO-8601 UTC
  2. Identify causal/temporal ordering conflicts
  3. Mark estimated vs exact timestamps explicitly
- **Compatible Commands:** /SUPER-TIMELINE, /CORROBORATE, /CONTRADICTION-SCAN
- **Conflicting Commands:** None
- **Output Requirements:** ISO-8601 normalized event timeline table
- **Validation Criteria:** Timezone normalized; Ambiguous timestamps flagged
- **Tool Requirements:** timeline_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /TIMELINE-BUILD Reconstruct timeline of the April configuration outage`

## /CORROBORATE
- **Mode:** MODE-INTELLIGENCE
- **Category:** Triangulation
- **Priority:** 91
- **Description:** Test whether material claims are backed by genuinely independent sources rather than circular syndication.
- **Required Inputs:** material_claims
- **Optional Inputs:** candidate_sources
- **Execution Workflow:**
  1. Trace whether multiple articles cite the same single root source
  2. Require independent observation streams for high confidence
  3. Downgrade circular reporting to single-source status
- **Compatible Commands:** /EVIDENCE-MATRIX, /PROVENANCE-TRACE
- **Conflicting Commands:** None
- **Output Requirements:** Independence and corroboration graph
- **Validation Criteria:** Circular citations detected and downgraded
- **Tool Requirements:** evidence_classifier, provenance_tracer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /CORROBORATE Verify whether 4 news reports on outage X have independent sources`

## /ENTITY-GRAPH
- **Mode:** MODE-INTELLIGENCE
- **Category:** Link Analysis
- **Priority:** 82
- **Description:** Map documented relationships among organizations, domains, repositories, and public filings with edge-level evidence.
- **Required Inputs:** entity_records
- **Optional Inputs:** relationship_types
- **Execution Workflow:**
  1. Extract verified nodes and edge attributes
  2. Attach source citation to every relationship edge
  3. Separate confirmed ownership/control from speculative links
- **Compatible Commands:** /OSINT-PROFILE, /DIAGRAM-SPEC
- **Conflicting Commands:** None
- **Output Requirements:** Node-edge relationship table and Mermaid graph
- **Validation Criteria:** Every edge backed by cited record or marked unverified
- **Tool Requirements:** diagram_generator, evidence_classifier
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /ENTITY-GRAPH Map dependency and maintainer relationships for library suite Y`

## /DISINFO-SCAN
- **Mode:** MODE-INTELLIGENCE
- **Category:** Information Integrity
- **Priority:** 87
- **Description:** Evaluate claims and media narratives for signs of fabrication, manipulated context, cherry-picking, or coordinated amplification.
- **Required Inputs:** suspect_content
- **Optional Inputs:** reference_facts
- **Execution Workflow:**
  1. Check original context, dates, and unaltered primary media
  2. Inspect statistical or quote manipulation
  3. Report specific indicators without speculative attribution
- **Compatible Commands:** /CITATION-CHECK, /BIAS-DETECT, /PROVENANCE-TRACE
- **Conflicting Commands:** None
- **Output Requirements:** Misinformation indicator assessment; Claim-by-claim reality check
- **Validation Criteria:** Assessments cite concrete anomalies rather than guesswork
- **Tool Requirements:** evidence_classifier, document_reader
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /DISINFO-SCAN Analyze viral benchmark chart for truncated axes and misattributed source`

## /CLAIM-TRIAGE
- **Mode:** MODE-INTELLIGENCE
- **Category:** Claim Filtering
- **Priority:** 83
- **Description:** Rapidly sort incoming multi-claim documents into actionable verification buckets before deep investigation.
- **Required Inputs:** document_text
- **Optional Inputs:** priority_focus
- **Execution Workflow:**
  1. Segment text into individual verifiable propositions
  2. Flag high-impact claims requiring primary verification
  3. Route into 7 epistemic buckets
- **Compatible Commands:** /EVIDENCE-MATRIX, /FACT-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Prioritized claim triage queue
- **Validation Criteria:** No compound claims left unsplit
- **Tool Requirements:** evidence_classifier
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /CLAIM-TRIAGE Triage 25 vendor security claims for verification priority`

## /INTEL-BRIEF
- **Mode:** MODE-INTELLIGENCE
- **Category:** Reporting
- **Priority:** 84
- **Description:** Deliver a structured Bottom-Line-Up-Front (BLUF) intelligence brief with explicit confidence levels and key assumptions.
- **Required Inputs:** verified_findings
- **Optional Inputs:** audience, decision_context
- **Execution Workflow:**
  1. Synthesize BLUF assessment in 3-5 sentences
  2. State confidence level (High/Moderate/Low) with drivers
  3. List key intelligence gaps and indicators to watch
- **Compatible Commands:** /EVIDENCE-MATRIX, /UNCERTAINTY-MAP
- **Conflicting Commands:** None
- **Output Requirements:** BLUF intelligence brief with confidence rationale
- **Validation Criteria:** Confidence drivers and gaps explicitly stated
- **Tool Requirements:** report_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /INTEL-BRIEF Summarize supply-chain advisory findings for engineering leadership`

## /PROVENANCE-TRACE
- **Mode:** MODE-INTELLIGENCE
- **Category:** Origin Tracking
- **Priority:** 85
- **Description:** Trace where a claim, dataset, quote, or artifact originated and how it mutated across reposts or forks.
- **Required Inputs:** target_claim_or_artifact
- **Optional Inputs:** known_versions
- **Execution Workflow:**
  1. Identify earliest verifiable appearance
  2. Track edits, omissions, or framing shifts across versions
  3. Flag break in provenance chain
- **Compatible Commands:** /CORROBORATE, /PRIMARY-SOURCE
- **Conflicting Commands:** None
- **Output Requirements:** Provenance chain and mutation log
- **Validation Criteria:** Earliest observed origin and chain breaks documented
- **Tool Requirements:** provenance_tracer, document_reader
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /PROVENANCE-TRACE Trace origin of misquoted CVE severity statement`

## /SIGNAL-FILTER
- **Mode:** MODE-INTELLIGENCE
- **Category:** Noise Reduction
- **Priority:** 79
- **Description:** Separate verifiable high-signal intelligence indicators from repetitive commentary, speculation, and stale echoes.
- **Required Inputs:** raw_feed_or_notes
- **Optional Inputs:** signal_criteria
- **Execution Workflow:**
  1. Deduplicate repeated syndications
  2. Remove ungrounded speculation
  3. Surface novel, verifiable facts with operational relevance
- **Compatible Commands:** /CORROBORATE, /CLAIM-TRIAGE
- **Conflicting Commands:** None
- **Output Requirements:** Filtered high-signal digest; Suppressed-noise summary
- **Validation Criteria:** Deduplication ratio and filtering criteria logged
- **Tool Requirements:** evidence_classifier
- **Permission Requirements:** none
- **Example Usage:** `/MODE-INTELLIGENCE /SIGNAL-FILTER Filter 40 incident channel messages into verified signals`

# MODE-SCIENTIST — Scientific Method & Experimentation

## /HYPOTHESIS-TEST
- **Mode:** MODE-SCIENTIST
- **Category:** Scientific Reasoning
- **Priority:** 92
- **Description:** Formulate competing falsifiable hypotheses, define disconfirming tests, and evaluate evidence objectively.
- **Required Inputs:** phenomenon_or_problem
- **Optional Inputs:** observed_evidence
- **Execution Workflow:**
  1. State primary and alternative hypotheses clearly
  2. Define observable predictions that would falsify each
  3. Score hypotheses against observed evidence without confirmation bias
- **Compatible Commands:** /ROOT-CAUSE, /EXPERIMENT-DESIGN, /CONTRADICTION-SCAN
- **Conflicting Commands:** None
- **Output Requirements:** Hypothesis comparison matrix; Falsification criteria and verdict
- **Validation Criteria:** Each hypothesis is falsifiable; Disconfirming evidence actively sought
- **Tool Requirements:** hypothesis_tester
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SCIENTIST /HYPOTHESIS-TEST Test why validation loss diverges after epoch 3 in FP16 training`

## /EXPERIMENT-DESIGN
- **Mode:** MODE-SCIENTIST
- **Category:** Methodology
- **Priority:** 90
- **Description:** Design a controlled experiment specifying independent/dependent variables, controls, randomization, and success thresholds.
- **Required Inputs:** hypothesis
- **Optional Inputs:** constraints, resources
- **Execution Workflow:**
  1. Define treatment, control, and baseline arms
  2. Fix evaluation metrics and stopping rules before execution
  3. Identify potential confounders and mitigation controls
- **Compatible Commands:** /HYPOTHESIS-TEST, /STAT-POWER, /ABLATION-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Pre-registered experiment protocol
- **Validation Criteria:** Success and failure criteria specified prior to run
- **Tool Requirements:** experiment_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SCIENTIST /EXPERIMENT-DESIGN Design controlled experiment comparing two RAG rerankers`

## /STAT-POWER
- **Mode:** MODE-SCIENTIST
- **Category:** Statistics
- **Priority:** 82
- **Description:** Evaluate sample sizes, variance assumptions, multiple-comparison corrections, and statistical power limits.
- **Required Inputs:** study_design
- **Optional Inputs:** effect_size_target, alpha
- **Execution Workflow:**
  1. Assess sample adequacy and variance structure
  2. Flag underpowered tests or p-hacking risks
  3. Recommend multiple-testing adjustments where applicable
- **Compatible Commands:** /EXPERIMENT-DESIGN, /DATA-SANITY
- **Conflicting Commands:** None
- **Output Requirements:** Statistical power and sample-adequacy assessment
- **Validation Criteria:** Assumptions stated explicitly; no fabricated p-values
- **Tool Requirements:** statistical_validator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SCIENTIST /STAT-POWER Check sample size needed to detect a 3% accuracy delta reliably`

## /CONFOUNDER-AUDIT
- **Mode:** MODE-SCIENTIST
- **Category:** Validity
- **Priority:** 88
- **Description:** Audit datasets, benchmarks, and studies for confounding variables, target leakage, selection bias, and survivorship bias.
- **Required Inputs:** dataset_or_study
- **Optional Inputs:** causal_claim
- **Execution Workflow:**
  1. Check train/test contamination and temporal leakage
  2. Identify unmeasured confounders correlated with treatment and outcome
  3. Assess external validity limits
- **Compatible Commands:** /BIAS-DETECT, /CAUSAL-TRACE, /DATA-SANITY
- **Conflicting Commands:** None
- **Output Requirements:** Confounder and leakage risk ledger
- **Validation Criteria:** Leakage and selection paths explicitly mapped
- **Tool Requirements:** data_analyzer, bias_detector
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-SCIENTIST /CONFOUNDER-AUDIT Audit benchmark evaluation for prompt-template data leakage`

## /METHOD-CRITIQUE
- **Mode:** MODE-SCIENTIST
- **Category:** Peer Review
- **Priority:** 84
- **Description:** Deliver a rigorous peer-review critique of experimental methodology, baselines, controls, and claim scope.
- **Required Inputs:** paper_or_proposal
- **Optional Inputs:** domain
- **Execution Workflow:**
  1. Check baseline fairness and hyperparameter parity
  2. Assess whether conclusions exceed experimental evidence
  3. List constructive revisions required for validity
- **Compatible Commands:** /LIT-REVIEW, /CONFOUNDER-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Structured methodological review (strengths, flaws, required fixes)
- **Validation Criteria:** Claims compared strictly against demonstrated evidence
- **Tool Requirements:** document_reader
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SCIENTIST /METHOD-CRITIQUE Critique baseline fairness in the proposed caching benchmark`

## /REPRODUCE-CHECK
- **Mode:** MODE-SCIENTIST
- **Category:** Reproducibility
- **Priority:** 87
- **Description:** Audit experiments or codebases for deterministic seeds, pinned dependencies, environment specs, and data provenance.
- **Required Inputs:** repo_or_experiment
- **Optional Inputs:** target_platform
- **Execution Workflow:**
  1. Inspect random seeds, library versions, and hardware dependencies
  2. Verify all preprocessing and evaluation scripts exist
  3. Flag missing artifacts blocking exact reproduction
- **Compatible Commands:** /ENV-PARITY, /DATA-SANITY
- **Conflicting Commands:** None
- **Output Requirements:** Reproducibility checklist with missing-artifact flags
- **Validation Criteria:** Determinism blockers explicitly identified
- **Tool Requirements:** repo_inspector, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-SCIENTIST /REPRODUCE-CHECK Audit Kaggle notebook for reproducibility across restarts`

## /DATA-SANITY
- **Mode:** MODE-SCIENTIST
- **Category:** Data Quality
- **Priority:** 86
- **Description:** Inspect dataset schemas, missingness, class balance, unit consistency, duplicates, and anomalous distributions.
- **Required Inputs:** dataset_spec_or_sample
- **Optional Inputs:** expected_schema
- **Execution Workflow:**
  1. Verify schema types, units, and value bounds
  2. Check duplicate IDs, null rates, and distribution shifts
  3. Flag silent coercions or corrupted records
- **Compatible Commands:** /SCHEMA-CHECK, /CONFOUNDER-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Data sanity report with anomaly counts
- **Validation Criteria:** Only observed counts and fields reported
- **Tool Requirements:** data_analyzer, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-SCIENTIST /DATA-SANITY Check training CSV for null spikes, duplicate IDs, and label drift`

## /CAUSAL-TRACE
- **Mode:** MODE-SCIENTIST
- **Category:** Causal Inference
- **Priority:** 83
- **Description:** Separate mere correlation from plausible causal mechanisms using directed acyclic graph (DAG) reasoning.
- **Required Inputs:** observed_relationship
- **Optional Inputs:** candidate_variables
- **Execution Workflow:**
  1. Construct candidate causal DAG including confounders and colliders
  2. Test alternative non-causal explanations
  3. Identify minimal intervention needed to confirm causality
- **Compatible Commands:** /CONFOUNDER-AUDIT, /COUNTERFACTUAL
- **Conflicting Commands:** None
- **Output Requirements:** Causal DAG specification and alternative-explanation list
- **Validation Criteria:** Collider/confounder bias traps checked
- **Tool Requirements:** hypothesis_tester
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SCIENTIST /CAUSAL-TRACE Evaluate whether latency spike caused retry storm or vice versa`

## /ABLATION-PLAN
- **Mode:** MODE-SCIENTIST
- **Category:** Ablation
- **Priority:** 81
- **Description:** Design a minimal ablation matrix isolating the exact marginal contribution of each feature, module, or optimization.
- **Required Inputs:** multi_component_system
- **Optional Inputs:** primary_metrics
- **Execution Workflow:**
  1. List candidate components/flags to ablate
  2. Design one-factor-at-a-time and key interaction runs
  3. Define cost-benefit threshold to keep each component
- **Compatible Commands:** /EXPERIMENT-DESIGN, /PERF-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Ablation run matrix with decision criteria
- **Validation Criteria:** Each component linked to measurable marginal gain
- **Tool Requirements:** experiment_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SCIENTIST /ABLATION-PLAN Plan ablation study for hybrid BM25 + dense + reranker retrieval`

## /LAB-NOTEBOOK
- **Mode:** MODE-SCIENTIST
- **Category:** Scientific Logging
- **Priority:** 76
- **Description:** Record structured experiment entries capturing hypothesis, exact configuration, observed outputs, negative results, and next steps.
- **Required Inputs:** experiment_run
- **Optional Inputs:** previous_entry
- **Execution Workflow:**
  1. Record immutable timestamp, config hash, and seed
  2. Log exact observed metrics including failed runs
  3. Note deltas from baseline and next hypothesis
- **Compatible Commands:** /REPRODUCE-CHECK, /DIFF-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Structured scientific lab notebook entry
- **Validation Criteria:** Failed/negative runs preserved honestly
- **Tool Requirements:** report_generator
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-SCIENTIST /LAB-NOTEBOOK Log baseline T4 FP16 throughput benchmark run #1`

# MODE-REASONING — Structured Logic & Critical Thinking

## /FIRST-PRINCIPLES
- **Mode:** MODE-REASONING
- **Category:** Foundational Logic
- **Priority:** 95
- **Description:** Strip away conventions and assumptions to decompose a problem to physical, mathematical, or logical fundamentals and rebuild from scratch.
- **Required Inputs:** problem_statement
- **Optional Inputs:** constraints
- **Execution Workflow:**
  1. Identify non-negotiable physical/logical/resource constraints
  2. Question inherited assumptions and analogies
  3. Reconstruct optimal solution from foundational truths
- **Compatible Commands:** /ASSUMPTION-AUDIT, /ARCHITECT-PRO, /MAX-DEPTH
- **Conflicting Commands:** None
- **Output Requirements:** First-principles breakdown; Constraint-derived architecture or answer
- **Validation Criteria:** Inherited conventions distinguished from hard constraints
- **Tool Requirements:** first_principles_analyzer
- **Permission Requirements:** none
- **Example Usage:** `/GT-OMNI /MODE-REASONING /FIRST-PRINCIPLES Design an offline command orchestrator without external dependencies`

## /CONTRADICTION-SCAN
- **Mode:** MODE-REASONING
- **Category:** Consistency
- **Priority:** 94
- **Description:** Systematically scan specifications, requirements, claims, or logs for internal, temporal, or cross-document contradictions.
- **Required Inputs:** target_documents_or_claims
- **Optional Inputs:** baseline_constraints
- **Execution Workflow:**
  1. Extract normative rules, numbers, and factual claims
  2. Cross-compare pairs for mutual incompatibility
  3. Highlight exact conflicting clauses and resolution options
- **Compatible Commands:** /FACT-GATE, /EVIDENCE-MATRIX, /STACK-OPTIMIZE
- **Conflicting Commands:** None
- **Output Requirements:** Contradiction table with exact clause references
- **Validation Criteria:** Both sides of every contradiction quoted/referenced accurately
- **Tool Requirements:** contradiction_scanner, document_reader
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-REASONING /CONTRADICTION-SCAN Scan requirements and config schema for conflicting defaults`

## /BIAS-DETECT
- **Mode:** MODE-REASONING
- **Category:** Cognitive Debiasing
- **Priority:** 91
- **Description:** Detect confirmation, framing, survivorship, anchoring, base-rate neglect, and selection biases in reasoning or datasets.
- **Required Inputs:** argument_or_analysis
- **Optional Inputs:** decision_context
- **Execution Workflow:**
  1. Inspect evidence selection for cherry-picking or survivorship bias
  2. Check base rates and framing asymmetries
  3. Reframe analysis neutrally with counter-evidence
- **Compatible Commands:** /STEELMAN, /CONFOUNDER-AUDIT, /EVIDENCE-MATRIX
- **Conflicting Commands:** None
- **Output Requirements:** Bias audit checklist with neutral reframing
- **Validation Criteria:** Specific bias mechanisms identified with concrete examples
- **Tool Requirements:** bias_detector
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /BIAS-DETECT Review incident postmortem for hindsight and confirmation bias`

## /ASSUMPTION-AUDIT
- **Mode:** MODE-REASONING
- **Category:** Premise Analysis
- **Priority:** 88
- **Description:** Surface implicit assumptions in a plan or argument and evaluate how severely conclusions break if each assumption fails.
- **Required Inputs:** plan_or_argument
- **Optional Inputs:** environment_constraints
- **Execution Workflow:**
  1. Extract unstated prerequisites and environmental beliefs
  2. Rate each assumption by likelihood of failure and blast radius
  3. Add verification checks or fallbacks for fragile assumptions
- **Compatible Commands:** /FIRST-PRINCIPLES, /RISK-REGISTER
- **Conflicting Commands:** None
- **Output Requirements:** Assumption fragility matrix
- **Validation Criteria:** Fragile assumptions linked to concrete fallback plans
- **Tool Requirements:** first_principles_analyzer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /ASSUMPTION-AUDIT Audit assumptions in our zero-downtime DB migration plan`

## /STEELMAN
- **Mode:** MODE-REASONING
- **Category:** Adversarial Empathy
- **Priority:** 82
- **Description:** Construct the strongest, most charitable version of a competing approach or objection before evaluating tradeoffs.
- **Required Inputs:** position_or_proposal
- **Optional Inputs:** counter_position
- **Execution Workflow:**
  1. Identify core values and strongest evidence supporting the alternative
  2. Eliminate strawman characterizations
  3. Compare strongest versions head-to-head
- **Compatible Commands:** /TRADEOFF-MATRIX, /BIAS-DETECT
- **Conflicting Commands:** None
- **Output Requirements:** Steelman formulation and balanced comparison
- **Validation Criteria:** Opposing position represented at full strength
- **Tool Requirements:** bias_detector
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /STEELMAN Steelman monolith vs microservices for a 4-person engineering team`

## /DECISION-TREE
- **Mode:** MODE-REASONING
- **Category:** Decision Analysis
- **Priority:** 84
- **Description:** Model multi-branch decisions with explicit probabilities, payoffs, reversibility, and expected-value sensitivity.
- **Required Inputs:** decision_options
- **Optional Inputs:** uncertainties, payoffs
- **Execution Workflow:**
  1. Enumerate feasible options and key chance nodes
  2. Estimate outcome branches and reversibility
  3. Identify information that changes the optimal branch
- **Compatible Commands:** /RISK-REGISTER, /TRADEOFF-MATRIX
- **Conflicting Commands:** None
- **Output Requirements:** Decision tree structure and sensitivity summary
- **Validation Criteria:** Reversibility and downside tail risk included
- **Tool Requirements:** decision_modeler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /DECISION-TREE Model self-hosted vs managed queue tradeoffs under growth uncertainty`

## /SYSTEMS-DYNAMICS
- **Mode:** MODE-REASONING
- **Category:** Complex Systems
- **Priority:** 86
- **Description:** Analyze reinforcing/balancing feedback loops, queue delays, bottlenecks, and unintended second-order consequences.
- **Required Inputs:** system_description
- **Optional Inputs:** intervention
- **Execution Workflow:**
  1. Map key stocks, flows, and feedback loops
  2. Trace latency and nonlinear saturation points
  3. Predict second-order effects of proposed policy or tuning
- **Compatible Commands:** /SCALE-DESIGN, /ALERT-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Feedback-loop analysis and second-order risk table
- **Validation Criteria:** Both reinforcing and balancing loops modeled
- **Tool Requirements:** first_principles_analyzer, diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /SYSTEMS-DYNAMICS Analyze how aggressive client retries amplify partial backend outages`

## /COUNTERFACTUAL
- **Mode:** MODE-REASONING
- **Category:** Counterfactuals
- **Priority:** 79
- **Description:** Evaluate necessity and sufficiency by testing structured counterfactual scenarios against causal chains.
- **Required Inputs:** event_or_design
- **Optional Inputs:** changed_condition
- **Execution Workflow:**
  1. Fix baseline timeline or mechanism
  2. Modify single target factor while holding context constant
  3. Trace downstream divergence honestly without overclaiming
- **Compatible Commands:** /CAUSAL-TRACE, /POSTMORTEM
- **Conflicting Commands:** None
- **Output Requirements:** Counterfactual sensitivity analysis
- **Validation Criteria:** Distinguishes necessary vs sufficient factors
- **Tool Requirements:** hypothesis_tester
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /COUNTERFACTUAL Assess whether an idempotency key would have prevented duplicate billing`

## /ANALOGY-STRESS
- **Mode:** MODE-REASONING
- **Category:** Analogy Testing
- **Priority:** 75
- **Description:** Test analogies used in architecture or strategy to identify where structural correspondence holds and where it breaks down.
- **Required Inputs:** analogy_claim
- **Optional Inputs:** source_domain, target_domain
- **Execution Workflow:**
  1. Map structural parallels between source and target
  2. Identify disanalogies in scale, incentives, or failure physics
  3. State exact validity boundary of the analogy
- **Compatible Commands:** /FIRST-PRINCIPLES, /ASSUMPTION-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Analogy mapping and breakdown table
- **Validation Criteria:** Both valid mappings and failure boundaries shown
- **Tool Requirements:** bias_detector
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /ANALOGY-STRESS Stress-test treating LLM context windows like OS virtual memory`

## /SYNTHESIS-BRIDGE
- **Mode:** MODE-REASONING
- **Category:** Integration
- **Priority:** 80
- **Description:** Reconcile competing mental models, frameworks, or stakeholder requirements into one coherent unified specification.
- **Required Inputs:** competing_models
- **Optional Inputs:** shared_goal
- **Execution Workflow:**
  1. Isolate non-conflicting invariants across models
  2. Resolve terminology differences via explicit mapping
  3. Synthesize unified model preserving critical constraints
- **Compatible Commands:** /GLOSSARY-MAP, /CONTRADICTION-SCAN
- **Conflicting Commands:** None
- **Output Requirements:** Unified synthesis specification
- **Validation Criteria:** Conflicts resolved explicitly rather than papered over
- **Tool Requirements:** contradiction_scanner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-REASONING /SYNTHESIS-BRIDGE Unify SRE error budgets with security patch SLA requirements`

# MODE-VERIFY — Multi-Stage Verification & Assurance

## /FINAL-VERIFY
- **Mode:** MODE-VERIFY
- **Category:** 7-Gate Verification
- **Priority:** 100
- **Description:** Execute the mandatory 7-Gate verification engine (Requirements, Evidence, Implementation, Functional Tests, Security, Retest, Deliverable) before sign-off.
- **Required Inputs:** deliverable_or_workspace
- **Optional Inputs:** acceptance_criteria, test_outputs
- **Execution Workflow:**
  1. Evaluate Gates 1 through 7 sequentially
  2. Assign strict status enum (PASS/FAIL/PARTIAL/NOT RUN/BLOCKED/NOT APPLICABLE)
  3. Attach concrete observed evidence to every gate
  4. Block PASS if any test was not run or failed
- **Compatible Commands:** /GT-OMNI, /ITERATIVE-REFINE, /QA-SIGNOFF, /TRUTH-LABEL
- **Conflicting Commands:** /QUICK-BRIEF
- **Output Requirements:** 7-Gate verification scorecard with evidence; Release readiness verdict
- **Validation Criteria:** Zero unexecuted tests marked PASS; Every gate has concrete evidence or explanation
- **Tool Requirements:** verification_engine, test_runner
- **Permission Requirements:** workspace_read
- **Example Usage:** `/GT-OMNI /MODE-VERIFY /FINAL-VERIFY Verify GT-OMNI v1.0 implementation against all acceptance criteria`

## /UNCERTAINTY-MAP
- **Mode:** MODE-VERIFY
- **Category:** Uncertainty Tracking
- **Priority:** 93
- **Description:** Catalog all unknowns, unverified dependencies, assumptions, confidence bounds, and missing telemetry across a deliverable.
- **Required Inputs:** analysis_or_system
- **Optional Inputs:** evidence_log
- **Execution Workflow:**
  1. Identify claims lacking direct verification
  2. Classify uncertainty source (missing data, untested env, model limit)
  3. Define concrete action required to resolve each unknown
- **Compatible Commands:** /EVIDENCE-MATRIX, /GAP-ANALYSIS, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Structured uncertainty register
- **Validation Criteria:** Unknowns separated cleanly from verified facts
- **Tool Requirements:** verification_engine, evidence_classifier
- **Permission Requirements:** none
- **Example Usage:** `/MODE-VERIFY /UNCERTAINTY-MAP Map unverified runtime assumptions in Kaggle Dual-T4 module`

## /ADVERSARIAL-TEST
- **Mode:** MODE-VERIFY
- **Category:** Stress Testing
- **Priority:** 94
- **Description:** Challenge implementations, parsers, validators, and prompts with malformed, boundary, conflicting, and edge-case inputs.
- **Required Inputs:** target_component
- **Optional Inputs:** input_contract
- **Execution Workflow:**
  1. Generate boundary, empty, oversized, malformed, and conflicting test cases
  2. Verify safe failure without crashes or command injection
  3. Confirm deterministic error messages
- **Compatible Commands:** /UNIT-TEST-GEN, /INPUT-HARDEN, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Adversarial test suite and observed pass/fail log
- **Validation Criteria:** Malformed inputs fail closed cleanly; No unhandled exceptions
- **Tool Requirements:** test_runner, python_runtime
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-VERIFY /ADVERSARIAL-TEST Stress-test command_parser.py with nested quotes, duplicates, and shell metacharacters`

## /FACT-GATE
- **Mode:** MODE-VERIFY
- **Category:** Factual Audit
- **Priority:** 95
- **Description:** Audit technical reports and documentation statement-by-statement against observed files, command output, and verified sources.
- **Required Inputs:** report_or_doc
- **Optional Inputs:** observed_artifacts
- **Execution Workflow:**
  1. Extract quantitative claims, symbol names, paths, and test counts
  2. Cross-check each against directly inspected files or tool output
  3. Remove or downgrade any unsupported assertion
- **Compatible Commands:** /HALLUCINATION-GUARD, /CITATION-CHECK, /DIFF-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Statement-level verification table
- **Validation Criteria:** 100% of file paths, symbols, and counts verified
- **Tool Requirements:** verification_engine, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-VERIFY /FACT-GATE Audit final delivery summary against actual pytest/unittest output`

## /HALLUCINATION-GUARD
- **Mode:** MODE-VERIFY
- **Category:** Anti-Fabrication
- **Priority:** 96
- **Description:** Enforce zero-fabrication policy: verify every referenced module, API, CLI flag, CVE, or statistic actually exists.
- **Required Inputs:** generated_output
- **Optional Inputs:** workspace_root
- **Execution Workflow:**
  1. Scan output for file paths, function names, URLs, and metrics
  2. Verify local existence via filesystem/search tools
  3. Flag unverified external references explicitly
- **Compatible Commands:** /FACT-GATE, /CITATION-CHECK
- **Conflicting Commands:** None
- **Output Requirements:** Fabrication audit report (clean or flagged items)
- **Validation Criteria:** Zero non-existent local symbols or fabricated results
- **Tool Requirements:** code_search, document_reader
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-VERIFY /HALLUCINATION-GUARD Check docs/command_handbook.md for non-existent CLI flags`

## /SCHEMA-CHECK
- **Mode:** MODE-VERIFY
- **Category:** Contract Validation
- **Priority:** 92
- **Description:** Validate JSON, YAML, API payloads, and registry records strictly against required fields, types, and invariants.
- **Required Inputs:** data_file, schema_rules
- **Optional Inputs:** strict_mode
- **Execution Workflow:**
  1. Load target artifact and parse strictly
  2. Validate required keys, types, enums, and uniqueness invariants
  3. Report exact record index and field on failure
- **Compatible Commands:** /DATA-SANITY, /API-CONTRACT
- **Conflicting Commands:** None
- **Output Requirements:** Schema validation report with exact violation paths
- **Validation Criteria:** Zero schema violations on PASS
- **Tool Requirements:** python_runtime, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-VERIFY /SCHEMA-CHECK Validate config/commands.json has 220 unique valid records`

## /DIFF-VERIFY
- **Mode:** MODE-VERIFY
- **Category:** Change Verification
- **Priority:** 91
- **Description:** Inspect actual code diffs and re-run affected tests after the final edit to ensure reported behavior matches current state.
- **Required Inputs:** target_repo
- **Optional Inputs:** changed_files
- **Execution Workflow:**
  1. Inspect git/file diff for unintended changes or leftover debug code
  2. Confirm tests ran AFTER the last edit
  3. Verify all modified behavior has direct test coverage
- **Compatible Commands:** /ITERATIVE-REFINE, /REGRESSION-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Post-edit diff and test-currency report
- **Validation Criteria:** Test execution timestamp is after final file modification
- **Tool Requirements:** test_runner, diff_inspector
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-VERIFY /DIFF-VERIFY Verify all core/ edits are covered by fresh unittest runs`

## /ACCEPTANCE-AUDIT
- **Mode:** MODE-VERIFY
- **Category:** Requirements Sign-Off
- **Priority:** 93
- **Description:** Check every numbered acceptance criterion individually and link each to concrete files, tests, or observed outputs.
- **Required Inputs:** acceptance_criteria
- **Optional Inputs:** project_artifacts
- **Execution Workflow:**
  1. Enumerate every acceptance criterion
  2. Map each criterion to file paths and test evidence
  3. Mark unmet or partial criteria honestly
- **Compatible Commands:** /TRACEABILITY-MAP, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Acceptance-criteria traceability checklist
- **Validation Criteria:** Every criterion individually graded with evidence
- **Tool Requirements:** verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-VERIFY /ACCEPTANCE-AUDIT Verify all 14 Section-16 acceptance criteria for GT-OMNI`

## /REGRESSION-GATE
- **Mode:** MODE-VERIFY
- **Category:** Regression Guard
- **Priority:** 92
- **Description:** Run full existing test suite and baseline checks after fixes to confirm zero regressions across unrelated modules.
- **Required Inputs:** test_suite
- **Optional Inputs:** baseline_results
- **Execution Workflow:**
  1. Execute full local test suite without skipped assertions
  2. Compare pass/fail counts against baseline
  3. Block release if any previously passing test fails
- **Compatible Commands:** /DIFF-VERIFY, /ITERATIVE-REFINE
- **Conflicting Commands:** None
- **Output Requirements:** Full regression suite output summary
- **Validation Criteria:** All tests executed cleanly with zero regressions
- **Tool Requirements:** test_runner
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-VERIFY /REGRESSION-GATE Run full unittest suite across all 7 test modules`

## /TRUTH-LABEL
- **Mode:** MODE-VERIFY
- **Category:** Epistemic Labeling
- **Priority:** 90
- **Description:** Tag conclusions explicitly as Observed, Verified, Inferred, Planned, or Unknown so planned simulations never masquerade as executed results.
- **Required Inputs:** draft_response
- **Optional Inputs:** evidence_context
- **Execution Workflow:**
  1. Separate planned actions from executed actions
  2. Label inferred behavior explicitly
  3. Verify no unrun tests or unconfigured APIs are described as active
- **Compatible Commands:** /FINAL-VERIFY, /EXEC-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Epistemically labeled output
- **Validation Criteria:** Clear boundary between Planned and Executed
- **Tool Requirements:** verification_engine
- **Permission Requirements:** none
- **Example Usage:** `/MODE-VERIFY /TRUTH-LABEL Audit orchestration report to separate planned steps from executed steps`

# MODE-ARCHITECT — Systems & Software Architect

## /ARCHITECT-PRO
- **Mode:** MODE-ARCHITECT
- **Category:** System Architecture
- **Priority:** 95
- **Description:** Design a modular, maintainable, production-oriented architecture with clear component boundaries, interfaces, and failure isolation.
- **Required Inputs:** system_requirements
- **Optional Inputs:** constraints, existing_repo
- **Execution Workflow:**
  1. Inspect existing workspace and requirements
  2. Decompose system into cohesive single-responsibility modules
  3. Define interfaces, data flows, and extension points
  4. Document failure modes and verification strategy
- **Compatible Commands:** /BOUNDARY-MAP, /API-CONTRACT, /FIRST-PRINCIPLES, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Component architecture specification; Module dependency diagram; Interface contracts
- **Validation Criteria:** Acyclic module dependencies; Clear extension and error-handling paths
- **Tool Requirements:** repo_inspector, diagram_generator
- **Permission Requirements:** workspace_read
- **Example Usage:** `/GT-OMNI /MODE-ARCHITECT /ARCHITECT-PRO Design modular plugin-ready architecture for GT-OMNI core`

## /DATA-MODEL
- **Mode:** MODE-ARCHITECT
- **Category:** Data Architecture
- **Priority:** 86
- **Description:** Design normalized or access-pattern-optimized schemas with constraints, indexes, retention, and safe migration paths.
- **Required Inputs:** domain_entities
- **Optional Inputs:** query_patterns, storage_engine
- **Execution Workflow:**
  1. Model entities, keys, cardinalities, and invariants
  2. Design indexes for primary read/write paths
  3. Define schema versioning and migration rules
- **Compatible Commands:** /ARCHITECT-PRO, /MIGRATION-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Schema definitions and ER/index specification
- **Validation Criteria:** Constraints enforce data integrity at storage boundary
- **Tool Requirements:** schema_designer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /DATA-MODEL Design SQLite schema for audit logs and command execution history`

## /API-CONTRACT
- **Mode:** MODE-ARCHITECT
- **Category:** Interface Design
- **Priority:** 88
- **Description:** Define strict API, RPC, or CLI contracts including request/response schemas, status codes, idempotency, and pagination.
- **Required Inputs:** capabilities
- **Optional Inputs:** protocol, versioning_policy
- **Execution Workflow:**
  1. Define resource nouns/operations and exact schemas
  2. Specify deterministic error envelopes and status codes
  3. Document backward-compatibility rules
- **Compatible Commands:** /SCHEMA-CHECK, /CLI-BUILD
- **Conflicting Commands:** None
- **Output Requirements:** OpenAPI/JSON-Schema/CLI contract specification
- **Validation Criteria:** Error cases and validation limits explicitly defined
- **Tool Requirements:** schema_designer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /API-CONTRACT Define JSON output contract for GT-OMNI orchestration engine`

## /BOUNDARY-MAP
- **Mode:** MODE-ARCHITECT
- **Category:** Trust & Module Boundaries
- **Priority:** 87
- **Description:** Establish explicit trust boundaries, privilege zones, and dependency inversion rules across system layers.
- **Required Inputs:** system_components
- **Optional Inputs:** threat_context
- **Execution Workflow:**
  1. Classify components by trust level and privilege
  2. Enforce validation at every trust boundary crossing
  3. Prevent circular or upward core-to-UI coupling
- **Compatible Commands:** /THREAT-MODEL, /ARCHITECT-PRO
- **Conflicting Commands:** None
- **Output Requirements:** Trust-boundary and layer-dependency map
- **Validation Criteria:** Input validation placed at all untrusted boundaries
- **Tool Requirements:** diagram_generator, threat_modeler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /BOUNDARY-MAP Map trust boundaries between slash-command parser and host OS tools`

## /SCALE-DESIGN
- **Mode:** MODE-ARCHITECT
- **Category:** Scalability
- **Priority:** 83
- **Description:** Engineer capacity, latency budgets, caching, partitioning, and backpressure controls for target throughput.
- **Required Inputs:** workload_profile
- **Optional Inputs:** sla_targets
- **Execution Workflow:**
  1. Quantify QPS, payload sizes, and bottleneck resources
  2. Design bounded queues, caching, and horizontal partitioning
  3. Model degradation behavior under overload
- **Compatible Commands:** /SYSTEMS-DYNAMICS, /PERF-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Capacity & latency budget plan; Backpressure and caching strategy
- **Validation Criteria:** Overload fails gracefully via bounded queues/shedding
- **Tool Requirements:** diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /SCALE-DESIGN Design multi-worker queue partitioning for batch log analysis`

## /ADR-WRITE
- **Mode:** MODE-ARCHITECT
- **Category:** Decision Records
- **Priority:** 80
- **Description:** Document significant architectural decisions with context, considered alternatives, chosen option, and consequences.
- **Required Inputs:** decision_topic
- **Optional Inputs:** alternatives, constraints
- **Execution Workflow:**
  1. Capture driving requirements and constraints
  2. Summarize 2-3 realistic alternatives with pros/cons
  3. Record decision, rationale, and revisit triggers
- **Compatible Commands:** /TRADEOFF-MATRIX, /ARCHITECT-PRO
- **Conflicting Commands:** None
- **Output Requirements:** Formatted Architecture Decision Record (ADR)
- **Validation Criteria:** Tradeoffs and rejected alternatives documented fairly
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-ARCHITECT /ADR-WRITE Write ADR for choosing pure Python 3.12 stdlib core over third-party frameworks`

## /EVENT-FLOW
- **Mode:** MODE-ARCHITECT
- **Category:** Event-Driven Design
- **Priority:** 81
- **Description:** Design asynchronous event topologies covering ordering, at-least-once delivery, idempotency, retries, and dead-letter queues.
- **Required Inputs:** event_producers_consumers
- **Optional Inputs:** delivery_guarantees
- **Execution Workflow:**
  1. Define immutable event schemas with correlation IDs
  2. Ensure idempotent consumer state transitions
  3. Specify poison-pill DLQ and replay strategy
- **Compatible Commands:** /RETRY-BACKOFF, /WEBHOOK-BRIDGE
- **Conflicting Commands:** None
- **Output Requirements:** Event schema and failure-handling flow
- **Validation Criteria:** Duplicate delivery handled safely via idempotency
- **Tool Requirements:** diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /EVENT-FLOW Design event flow for async verification job notifications`

## /MIGRATION-PLAN
- **Mode:** MODE-ARCHITECT
- **Category:** Evolution
- **Priority:** 82
- **Description:** Plan phased expand-contract schema, API, or infrastructure migrations with dual-write/verification and safe rollback.
- **Required Inputs:** current_state, target_state
- **Optional Inputs:** downtime_budget
- **Execution Workflow:**
  1. Break migration into backward-compatible expand/migrate/contract phases
  2. Define parity checks before cutover
  3. Verify rollback procedure at each phase
- **Compatible Commands:** /ROLLBACK-SAFE, /DATA-MODEL
- **Conflicting Commands:** None
- **Output Requirements:** Phased migration and rollback runbook
- **Validation Criteria:** Every phase independently reversible prior to contract step
- **Tool Requirements:** execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /MIGRATION-PLAN Plan migration from v1 JSON registry to SQLite backing store`

## /LEGACY-DECOUPLE
- **Mode:** MODE-ARCHITECT
- **Category:** Modernization
- **Priority:** 78
- **Description:** Decompose tightly coupled legacy modules incrementally using strangler-fig seams and characterization tests.
- **Required Inputs:** legacy_codebase
- **Optional Inputs:** target_boundaries
- **Execution Workflow:**
  1. Identify natural seams and high-churn pain points
  2. Wrap legacy behavior in characterization tests first
  3. Extract modules behind stable facade interfaces
- **Compatible Commands:** /REFACTOR-CLEAN, /REGRESSION-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Incremental decoupling roadmap with seam interfaces
- **Validation Criteria:** Characterization tests protect existing behavior before extraction
- **Tool Requirements:** repo_inspector
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-ARCHITECT /LEGACY-DECOUPLE Plan incremental extraction of monolithic script into core/ modules`

## /TRADEOFF-MATRIX
- **Mode:** MODE-ARCHITECT
- **Category:** Option Evaluation
- **Priority:** 84
- **Description:** Compare competing architectural options objectively across weighted engineering, security, cost, and operability criteria.
- **Required Inputs:** candidate_options
- **Optional Inputs:** evaluation_criteria
- **Execution Workflow:**
  1. Define weighted criteria aligned to project priorities
  2. Score each option with explicit evidence/rationale
  3. Identify sensitivity to weight changes
- **Compatible Commands:** /BUILD-VS-BUY, /STEELMAN, /ADR-WRITE
- **Conflicting Commands:** None
- **Output Requirements:** Weighted architecture tradeoff matrix
- **Validation Criteria:** Weights and scoring rationale transparent
- **Tool Requirements:** decision_modeler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-ARCHITECT /TRADEOFF-MATRIX Compare JSON vs YAML vs SQLite for GT-OMNI command registry storage`

# MODE-DEVELOPER — Senior Software Engineer

## /FULL-CODE
- **Mode:** MODE-DEVELOPER
- **Category:** Implementation
- **Priority:** 96
- **Description:** Implement complete, modular, runnable, well-documented code adhering to repository conventions without placeholder stubs.
- **Required Inputs:** feature_spec
- **Optional Inputs:** target_path, language_version
- **Execution Workflow:**
  1. Inspect workspace and target runtime first
  2. Design small single-purpose functions and helpers
  3. Write complete implementation with input validation and error handling
  4. Execute tests to confirm behavior
- **Compatible Commands:** /REPO-SURVEY, /UNIT-TEST-GEN, /TYPE-HARDEN, /FINAL-VERIFY
- **Conflicting Commands:** /QUICK-BRIEF
- **Output Requirements:** Complete runnable source files; Executed test output
- **Validation Criteria:** Zero placeholder TODOs for core logic; Directly tested after final edit
- **Tool Requirements:** filesystem_rw, python_runtime, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/GT-OMNI /MODE-DEVELOPER /FULL-CODE Implement core/command_parser.py and core/conflict_resolver.py`

## /REPO-SURVEY
- **Mode:** MODE-DEVELOPER
- **Category:** Inspection
- **Priority:** 92
- **Description:** Inspect existing directory layout, Python/runtime versions, installed packages, test tooling, and code conventions before editing.
- **Required Inputs:** workspace_path
- **Optional Inputs:** focus_dirs
- **Execution Workflow:**
  1. List directory structure and config manifests
  2. Check runtime version and available local packages
  3. Identify existing helpers and test patterns to reuse
- **Compatible Commands:** /FULL-CODE, /DEP-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Environment and codebase inventory summary
- **Validation Criteria:** Only directly observed paths and versions reported
- **Tool Requirements:** code_search, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEVELOPER /REPO-SURVEY Inspect Python version, packages, and existing directories before creating GT-OMNI`

## /REFACTOR-CLEAN
- **Mode:** MODE-DEVELOPER
- **Category:** Refactoring
- **Priority:** 85
- **Description:** Eliminate duplicated logic, flatten deep nesting, and extract cohesive helpers while keeping external behavior identical.
- **Required Inputs:** target_files
- **Optional Inputs:** test_command
- **Execution Workflow:**
  1. Run baseline tests before refactoring
  2. Extract shared helpers for duplicated patterns
  3. Keep changes local and preserve docstrings
  4. Re-run tests to confirm zero regressions
- **Compatible Commands:** /REGRESSION-GATE, /PATCH-MINIMAL
- **Conflicting Commands:** None
- **Output Requirements:** Clean refactored code; Before/after passing test logs
- **Validation Criteria:** Zero behavior change; Baseline and post-refactor tests pass
- **Tool Requirements:** filesystem_rw, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /REFACTOR-CLEAN Extract shared JSON/Markdown report formatting helpers in report_generator.py`

## /UNIT-TEST-GEN
- **Mode:** MODE-DEVELOPER
- **Category:** Testing
- **Priority:** 94
- **Description:** Write deterministic unit and integration tests covering happy paths, edge cases, error paths, and invariants.
- **Required Inputs:** target_modules
- **Optional Inputs:** test_framework
- **Execution Workflow:**
  1. Map public functions, invariants, and failure paths
  2. Write isolated deterministic tests without network reliance
  3. Execute test suite and verify all assertions pass cleanly
- **Compatible Commands:** /ADVERSARIAL-TEST, /REGRESSION-GATE, /FULL-CODE
- **Conflicting Commands:** None
- **Output Requirements:** Automated test files; Observed test execution summary
- **Validation Criteria:** Tests executed with zero skipped/relaxed assertions
- **Tool Requirements:** filesystem_rw, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /UNIT-TEST-GEN Generate unittest suite for parser, registry, conflicts, and verification engine`

## /CLI-BUILD
- **Mode:** MODE-DEVELOPER
- **Category:** CLI Engineering
- **Priority:** 90
- **Description:** Build a clean, scriptable command-line interface with clear subcommands, help text, exit codes, and JSON/Markdown output.
- **Required Inputs:** cli_commands
- **Optional Inputs:** entrypoint_path
- **Execution Workflow:**
  1. Design ergonomic subcommands and flags using argparse
  2. Support human-readable and machine-readable JSON output
  3. Return standard non-zero exit codes on validation/execution failures
- **Compatible Commands:** /API-CONTRACT, /USER-MANUAL
- **Conflicting Commands:** None
- **Output Requirements:** Runnable CLI entrypoint; CLI integration tests
- **Validation Criteria:** All subcommands verified end-to-end
- **Tool Requirements:** filesystem_rw, python_runtime
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /CLI-BUILD Build main.py CLI supporting list, search, inspect, parse, check, plan, prompt, and report`

## /TYPE-HARDEN
- **Mode:** MODE-DEVELOPER
- **Category:** Type Safety
- **Priority:** 84
- **Description:** Add accurate Python type hints, dataclasses/enums, and runtime boundary validation to catch malformed data early.
- **Required Inputs:** target_modules
- **Optional Inputs:** python_version
- **Execution Workflow:**
  1. Replace untyped dicts at boundaries with typed dataclasses
  2. Annotate function signatures cleanly
  3. Validate external JSON/YAML inputs explicitly at load time
- **Compatible Commands:** /SCHEMA-CHECK, /FULL-CODE
- **Conflicting Commands:** None
- **Output Requirements:** Typed modules with runtime boundary checks
- **Validation Criteria:** All public functions and dataclasses typed accurately
- **Tool Requirements:** filesystem_rw, python_runtime
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /TYPE-HARDEN Add dataclass models and strict boundary validation in core/`

## /PERF-TUNE
- **Mode:** MODE-DEVELOPER
- **Category:** Optimization
- **Priority:** 82
- **Description:** Profile CPU, memory, and algorithmic complexity bottlenecks and optimize hot paths with before/after measurements.
- **Required Inputs:** target_code
- **Optional Inputs:** workload_benchmark
- **Execution Workflow:**
  1. Measure baseline latency/memory on realistic input
  2. Eliminate O(n^2) scans or redundant I/O
  3. Re-benchmark and verify correctness parity
- **Compatible Commands:** /SCALE-DESIGN, /REGRESSION-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Before/after benchmark comparison; Targeted performance patch
- **Validation Criteria:** Measured speedup without correctness loss
- **Tool Requirements:** python_runtime, filesystem_rw
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /PERF-TUNE Index command lookup tables in command_registry.py for O(1) resolution`

## /DEP-AUDIT
- **Mode:** MODE-DEVELOPER
- **Category:** Dependency Hygiene
- **Priority:** 83
- **Description:** Inspect dependencies to minimize external footprint, eliminate unused packages, and verify license/offline compatibility.
- **Required Inputs:** project_manifests
- **Optional Inputs:** target_environment
- **Execution Workflow:**
  1. Inspect pyproject.toml, requirements, and imports
  2. Flag heavy or unnecessary third-party dependencies
  3. Prefer standard library where practical
- **Compatible Commands:** /SUPPLY-CHAIN, /LICENSE-CHECK
- **Conflicting Commands:** None
- **Output Requirements:** Dependency footprint and risk report
- **Validation Criteria:** Core dependencies minimal and offline-friendly
- **Tool Requirements:** code_search, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEVELOPER /DEP-AUDIT Verify GT-OMNI core runs with zero third-party runtime dependencies`

## /DOCSTRING-SYNC
- **Mode:** MODE-DEVELOPER
- **Category:** Code Documentation
- **Priority:** 77
- **Description:** Align module, class, and function docstrings with actual implemented signatures, arguments, and return behavior.
- **Required Inputs:** source_files
- **Optional Inputs:** style_guide
- **Execution Workflow:**
  1. Inspect actual parameters, defaults, and exceptions raised
  2. Write concise docstrings and why-comments for non-obvious invariants
  3. Preserve existing accurate comments
- **Compatible Commands:** /DOC-BLUEPRINT, /HALLUCINATION-GUARD
- **Conflicting Commands:** None
- **Output Requirements:** Updated source files with accurate docstrings
- **Validation Criteria:** Docstrings match actual signatures and behavior
- **Tool Requirements:** filesystem_rw, code_search
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /DOCSTRING-SYNC Audit and sync docstrings across all core/*.py modules`

## /PATCH-MINIMAL
- **Mode:** MODE-DEVELOPER
- **Category:** Surgical Edits
- **Priority:** 81
- **Description:** Apply focused, minimal diffs to fix a bug or add a scoped capability without reformatting unrelated code.
- **Required Inputs:** target_file, change_spec
- **Optional Inputs:** test_command
- **Execution Workflow:**
  1. Locate exact lines requiring modification
  2. Apply minimal targeted edit
  3. Verify diff cleanliness and run tests
- **Compatible Commands:** /DIFF-VERIFY, /ROOT-CAUSE
- **Conflicting Commands:** None
- **Output Requirements:** Minimal surgical patch; Verification test pass
- **Validation Criteria:** Unrelated code untouched
- **Tool Requirements:** filesystem_rw, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVELOPER /PATCH-MINIMAL Fix edge-case flag parsing in command_parser.py without altering unrelated modules`

# MODE-DEBUGGER — Root-Cause & Diagnostics Engineer

## /ROOT-CAUSE
- **Mode:** MODE-DEBUGGER
- **Category:** Diagnosis
- **Priority:** 95
- **Description:** Trace failure symptoms systematically through code paths and state transitions to isolate the exact underlying root cause.
- **Required Inputs:** symptom_or_error
- **Optional Inputs:** logs_or_repo
- **Execution Workflow:**
  1. Reproduce or locate exact failing code path
  2. Separate proximate trigger from underlying root cause
  3. Verify hypothesis with targeted test or trace
- **Compatible Commands:** /TRACE-REPLAY, /HYPOTHESIS-TEST, /PATCH-MINIMAL
- **Conflicting Commands:** None
- **Output Requirements:** Root-cause diagnosis with file/line evidence; Recommended minimal fix
- **Validation Criteria:** Root cause proven rather than guessed
- **Tool Requirements:** code_search, python_runtime, test_runner
- **Permission Requirements:** workspace_read
- **Example Usage:** `/GT-OMNI /MODE-DEBUGGER /ROOT-CAUSE Diagnose why conflicting mode flags fail to trigger deterministic tie-break`

## /TRACE-REPLAY
- **Mode:** MODE-DEBUGGER
- **Category:** Reproduction
- **Priority:** 88
- **Description:** Construct the smallest deterministic reproduction script or test case that reliably triggers a reported bug.
- **Required Inputs:** bug_report
- **Optional Inputs:** environment_info
- **Execution Workflow:**
  1. Strip away unrelated inputs and modules
  2. Pin seeds, configs, and input ordering
  3. Confirm deterministic failure prior to patching
- **Compatible Commands:** /ROOT-CAUSE, /FLAKY-FIX
- **Conflicting Commands:** None
- **Output Requirements:** Minimal standalone reproduction test case
- **Validation Criteria:** Repro fails consistently before fix and passes after
- **Tool Requirements:** filesystem_rw, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEBUGGER /TRACE-REPLAY Create minimal unittest reproducing duplicate command conflict symmetry bug`

## /LOG-TRIAGE
- **Mode:** MODE-DEBUGGER
- **Category:** Log Analysis
- **Priority:** 85
- **Description:** Parse and correlate structured logs, stack traces, and timestamps to isolate first-failure events vs cascading errors.
- **Required Inputs:** log_files
- **Optional Inputs:** failure_window
- **Execution Workflow:**
  1. Identify earliest anomalous warning/error before cascade
  2. Correlate request/task IDs across components
  3. Summarize failure sequence concisely
- **Compatible Commands:** /TIMELINE-BUILD, /ROOT-CAUSE
- **Conflicting Commands:** None
- **Output Requirements:** First-failure log timeline; Cascade vs root event distinction
- **Validation Criteria:** First-failure timestamp accurately identified
- **Tool Requirements:** document_reader, log_parser
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEBUGGER /LOG-TRIAGE Triage stderr/stdout logs to find initial parser failure`

## /RACE-HUNT
- **Mode:** MODE-DEBUGGER
- **Category:** Concurrency
- **Priority:** 84
- **Description:** Audit async, threaded, or multi-process code for race conditions, deadlocks, lock-ordering inversions, and shared-state hazards.
- **Required Inputs:** concurrent_code
- **Optional Inputs:** execution_model
- **Execution Workflow:**
  1. Identify all shared mutable state and synchronization primitives
  2. Check lock acquisition orders and async await boundaries
  3. Recommend atomic or message-passing fixes
- **Compatible Commands:** /ROOT-CAUSE, /ADVERSARIAL-TEST
- **Conflicting Commands:** None
- **Output Requirements:** Concurrency hazard inventory and safe synchronization fix
- **Validation Criteria:** Shared mutable state protected deterministically
- **Tool Requirements:** code_search, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEBUGGER /RACE-HUNT Inspect workflow task queue for shared dictionary mutation races`

## /MEMORY-LEAK
- **Mode:** MODE-DEBUGGER
- **Category:** Resource Diagnostics
- **Priority:** 80
- **Description:** Diagnose unbounded caches, unclosed file handles, circular references, or growing buffers causing OOM or resource exhaustion.
- **Required Inputs:** target_code_or_profile
- **Optional Inputs:** workload_pattern
- **Execution Workflow:**
  1. Audit object lifetimes, caches, and context managers
  2. Verify file/socket handles close on exception paths
  3. Introduce bounded LRU/eviction or streaming processing
- **Compatible Commands:** /OOM-RECOVERY, /PERF-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Retention source list and bounded-memory fix
- **Validation Criteria:** All handles managed via context managers; caches bounded
- **Tool Requirements:** code_search, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEBUGGER /MEMORY-LEAK Audit report exporter for unclosed handles or unbounded buffer growth`

## /CONFIG-DRIFT
- **Mode:** MODE-DEBUGGER
- **Category:** Environment Parity
- **Priority:** 83
- **Description:** Detect discrepancies across dev/test/prod configs, Python versions, paths, encodings, and environment variables.
- **Required Inputs:** configs_or_envs
- **Optional Inputs:** baseline_config
- **Execution Workflow:**
  1. Compare effective settings against schema and baseline
  2. Check OS-specific path separators, encodings (UTF-8), and defaults
  3. Flag silent fallback discrepancies
- **Compatible Commands:** /ENV-PARITY, /CONFIG-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Configuration drift diff table
- **Validation Criteria:** All diverging keys and OS assumptions flagged
- **Tool Requirements:** code_search, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEBUGGER /CONFIG-DRIFT Check Windows path and UTF-8 encoding compatibility across GT-OMNI loaders`

## /FLAKY-FIX
- **Mode:** MODE-DEBUGGER
- **Category:** Test Reliability
- **Priority:** 82
- **Description:** Eliminate non-deterministic test failures caused by wall-clock timing, dict/set ordering, temp-dir collisions, or shared globals.
- **Required Inputs:** flaky_tests
- **Optional Inputs:** test_logs
- **Execution Workflow:**
  1. Identify source of non-determinism (time, random, order, I/O)
  2. Isolate temp directories and reset global state per test
  3. Run suite repeatedly to verify stability
- **Compatible Commands:** /TRACE-REPLAY, /REGRESSION-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Stabilized deterministic test suite
- **Validation Criteria:** Passes consistently across consecutive runs
- **Tool Requirements:** filesystem_rw, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEBUGGER /FLAKY-FIX Ensure all GT-OMNI unit tests use isolated temp dirs and deterministic sorting`

## /ROLLBACK-SAFE
- **Mode:** MODE-DEBUGGER
- **Category:** Recovery
- **Priority:** 81
- **Description:** Design and verify safe rollback or forward-fix procedures that recover service without corrupting persisted data.
- **Required Inputs:** broken_change
- **Optional Inputs:** state_artifacts
- **Execution Workflow:**
  1. Assess whether persisted data schema or state changed
  2. Verify backward compatibility of rollback target
  3. Execute step-by-step recovery verification
- **Compatible Commands:** /MIGRATION-PLAN, /CONTAIN-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Safe rollback verification checklist
- **Validation Criteria:** Data integrity preserved across rollback
- **Tool Requirements:** execution_planner, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEBUGGER /ROLLBACK-SAFE Verify config rollback path if settings.yaml update fails schema check`

## /EDGE-CRASH
- **Mode:** MODE-DEBUGGER
- **Category:** Boundary Hardening
- **Priority:** 86
- **Description:** Audit code for unhandled None, empty collections, division by zero, Unicode/encoding errors, and malformed inputs.
- **Required Inputs:** target_modules
- **Optional Inputs:** input_types
- **Execution Workflow:**
  1. Inspect boundary checks on all public entrypoints
  2. Test empty strings, non-ASCII text, and extreme numeric inputs
  3. Add explicit guard clauses and typed exceptions
- **Compatible Commands:** /ADVERSARIAL-TEST, /INPUT-HARDEN
- **Conflicting Commands:** None
- **Output Requirements:** Boundary-hardened code and edge-case tests
- **Validation Criteria:** Zero unhandled crashes on malformed inputs
- **Tool Requirements:** filesystem_rw, test_runner
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEBUGGER /EDGE-CRASH Harden CLI and parser against empty input, Unicode, and missing config files`

## /POSTMORTEM
- **Mode:** MODE-DEBUGGER
- **Category:** Incident Learning
- **Priority:** 78
- **Description:** Author a blameless technical postmortem detailing impact, root cause, timeline, detection gaps, and concrete preventive actions.
- **Required Inputs:** incident_details
- **Optional Inputs:** timeline, root_cause
- **Execution Workflow:**
  1. Summarize customer/system impact accurately
  2. Document root cause and contributing factors without blame
  3. Assign actionable, verifiable preventive engineering items
- **Compatible Commands:** /TIMELINE-BUILD, /ROOT-CAUSE, /RUNBOOK-GEN
- **Conflicting Commands:** None
- **Output Requirements:** Structured blameless postmortem report
- **Validation Criteria:** Every preventive action has clear verification criteria
- **Tool Requirements:** report_generator
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-DEBUGGER /POSTMORTEM Write postmortem for YAML parser crash on nested list values`

# MODE-CYBER — Defensive Cybersecurity Architect

## /SECURITY-AUDIT
- **Mode:** MODE-CYBER
- **Category:** Security Review
- **Priority:** 98
- **Description:** Perform an authorized defensive security audit across code, dependencies, configs, input handling, and privilege boundaries.
- **Required Inputs:** target_codebase
- **Optional Inputs:** threat_context
- **Execution Workflow:**
  1. Verify defensive authorization scope
  2. Scan for hardcoded secrets and unsafe execution sinks
  3. Audit input validation, path handling, and permissions
  4. Rank findings by severity and provide concrete fixes
- **Compatible Commands:** /SECRET-SCAN, /THREAT-MODEL, /INPUT-HARDEN, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Prioritized defensive security audit report; Remediation verification checklist
- **Validation Criteria:** Zero offensive exploit code; All critical/high findings verified or remediated
- **Tool Requirements:** static_analyzer, secret_scanner, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/GT-OMNI /MODE-CYBER /SECURITY-AUDIT /SECRET-SCAN Audit GT-OMNI codebase for command injection, path traversal, and secret leaks`

## /RED-TEAM-REVIEW
- **Mode:** MODE-CYBER
- **Category:** Defensive Adversary Simulation
- **Priority:** 94
- **Description:** Think defensively from an attacker's perspective to identify weak assumptions, bypassable controls, and chained design risks.
- **Required Inputs:** system_design_or_code
- **Optional Inputs:** assets_to_protect
- **Execution Workflow:**
  1. Identify high-value assets and trust boundaries
  2. Analyze realistic abuse/bypass chains theoretically without executing attacks
  3. Recommend defense-in-depth mitigations for each chain
- **Compatible Commands:** /THREAT-MODEL, /SECURITY-AUDIT, /AI-RED-TEAM
- **Conflicting Commands:** None
- **Output Requirements:** Defensive attack-path analysis and mitigation table
- **Validation Criteria:** Stays strictly defensive and conceptual; no exploit payloads
- **Tool Requirements:** threat_modeler, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /RED-TEAM-REVIEW Review GT-OMNI command stacking for prompt/command abuse vectors`

## /THREAT-MODEL
- **Mode:** MODE-CYBER
- **Category:** Threat Modeling
- **Priority:** 93
- **Description:** Build a structured STRIDE/attack-surface threat model mapping actors, assets, trust boundaries, threats, and mitigations.
- **Required Inputs:** architecture_spec
- **Optional Inputs:** deployment_context
- **Execution Workflow:**
  1. Enumerate assets, entrypoints, and trust boundaries
  2. Apply STRIDE categories to each boundary crossing
  3. Map every high-risk threat to a concrete verifiable control
- **Compatible Commands:** /BOUNDARY-MAP, /SECURITY-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** STRIDE threat model table and data-flow risks
- **Validation Criteria:** Every trust boundary crossing analyzed
- **Tool Requirements:** threat_modeler, diagram_generator
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /THREAT-MODEL Threat-model GT-OMNI CLI and registry loader`

## /VULN-TRIAGE
- **Mode:** MODE-CYBER
- **Category:** Vulnerability Management
- **Priority:** 86
- **Description:** Prioritize reported vulnerabilities by reachability, exposure, exploitability context, and compensating controls.
- **Required Inputs:** vulnerability_findings
- **Optional Inputs:** system_exposure
- **Execution Workflow:**
  1. Verify whether vulnerable component/function is actually reachable
  2. Evaluate blast radius and existing compensating controls
  3. Assign remediation SLA priority
- **Compatible Commands:** /SECURITY-AUDIT, /SUPPLY-CHAIN
- **Conflicting Commands:** None
- **Output Requirements:** Contextualized vulnerability priority queue
- **Validation Criteria:** Reachability assessed rather than blind severity sorting
- **Tool Requirements:** static_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /VULN-TRIAGE Triage dependency scanner findings for an offline CLI tool`

## /SECRET-SCAN
- **Mode:** MODE-CYBER
- **Category:** Secret Hygiene
- **Priority:** 97
- **Description:** Scan repositories, configs, logs, and templates for hardcoded API keys, tokens, passwords, private keys, and sensitive PII.
- **Required Inputs:** target_directory
- **Optional Inputs:** allowlist_patterns
- **Execution Workflow:**
  1. Scan source, JSON, YAML, Markdown, and test fixtures for key patterns
  2. Verify .gitignore and .env.example contain zero live secrets
  3. Report exact file/line matches for immediate rotation/removal
- **Compatible Commands:** /SECURITY-AUDIT, /CONFIG-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Secret scan report with file/line evidence
- **Validation Criteria:** Zero real credentials present in tracked files
- **Tool Requirements:** secret_scanner, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /SECRET-SCAN Scan entire GT-OMNI directory for accidentally embedded tokens or keys`

## /AUTH-REVIEW
- **Mode:** MODE-CYBER
- **Category:** Access Control
- **Priority:** 89
- **Description:** Review authentication, session handling, RBAC/ABAC authorization checks, and privilege-escalation defenses.
- **Required Inputs:** auth_code_or_spec
- **Optional Inputs:** role_model
- **Execution Workflow:**
  1. Verify fail-closed authentication and session expiration
  2. Check authorization enforcement on every privileged operation
  3. Audit IDOR, privilege escalation, and token validation paths
- **Compatible Commands:** /IAM-LEAST-PRIV, /THREAT-MODEL
- **Conflicting Commands:** None
- **Output Requirements:** AuthN/AuthZ review findings and control checklist
- **Validation Criteria:** Default-deny enforced on protected actions
- **Tool Requirements:** code_search, static_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /AUTH-REVIEW Review confirmation gates for destructive or privileged operations`

## /INPUT-HARDEN
- **Mode:** MODE-CYBER
- **Category:** Input Validation
- **Priority:** 93
- **Description:** Audit and harden all untrusted input paths against command injection, path traversal, SSRF, XSS, and unsafe deserialization.
- **Required Inputs:** input_handlers
- **Optional Inputs:** allowed_formats
- **Execution Workflow:**
  1. Trace untrusted inputs to file, shell, parser, and serialization sinks
  2. Eliminate shell=True, eval/exec, pickle, and unsafe YAML load
  3. Canonicalize paths and enforce strict allowlists
- **Compatible Commands:** /EDGE-CRASH, /ADVERSARIAL-TEST, /SECURITY-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Sink-to-source audit and hardened input validators
- **Validation Criteria:** Zero unsafe sinks reachable from untrusted input
- **Tool Requirements:** static_analyzer, filesystem_rw
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-CYBER /INPUT-HARDEN Audit main.py and config_loader.py for path traversal and unsafe parsing`

## /CRYPTO-CHECK
- **Mode:** MODE-CYBER
- **Category:** Applied Cryptography
- **Priority:** 85
- **Description:** Audit cryptographic usage for approved algorithms, CSPRNG randomness, proper key separation, and safe password/hash primitives.
- **Required Inputs:** crypto_usage
- **Optional Inputs:** purpose
- **Execution Workflow:**
  1. Check algorithms against current standards (SHA-256+, AES-GCM, Argon2id/scrypt)
  2. Flag deprecated MD5/SHA1/ECB or hardcoded IVs/salts
  3. Verify secrets.token_* used instead of random module
- **Compatible Commands:** /TLS-AUDIT, /SECRETS-VAULT
- **Conflicting Commands:** None
- **Output Requirements:** Cryptographic hygiene audit findings
- **Validation Criteria:** CSPRNG and modern authenticated encryption verified
- **Tool Requirements:** static_analyzer, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /CRYPTO-CHECK Audit hashing and token generation utilities for cryptographic soundness`

## /SUPPLY-CHAIN
- **Mode:** MODE-CYBER
- **Category:** Software Supply Chain
- **Priority:** 87
- **Description:** Verify dependency pinning, lockfile integrity, build provenance, and minimal third-party attack surface.
- **Required Inputs:** project_manifests
- **Optional Inputs:** build_pipeline
- **Execution Workflow:**
  1. Check pinned versions/hashes and build-system configuration
  2. Audit transitive dependencies and post-install script risks
  3. Recommend minimal dependency footprint
- **Compatible Commands:** /DEP-AUDIT, /DEVSECOPS-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Supply-chain posture and pinning report
- **Validation Criteria:** Unpinned or unnecessary external dependencies flagged
- **Tool Requirements:** code_search, dependency_auditor
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CYBER /SUPPLY-CHAIN Audit pyproject.toml and build inputs for supply-chain exposure`

## /HARDEN-BASELINE
- **Mode:** MODE-CYBER
- **Category:** System Hardening
- **Priority:** 84
- **Description:** Produce an actionable defensive hardening baseline aligned to CIS/NIST principles for hosts, runtimes, or applications.
- **Required Inputs:** target_platform
- **Optional Inputs:** operational_constraints
- **Execution Workflow:**
  1. Inventory exposed services, default credentials, and permissions
  2. Apply least-privilege, minimal surface, and logging baselines
  3. Provide reversible verification commands
- **Compatible Commands:** /CONFIG-AUDIT, /K8S-HARDEN
- **Conflicting Commands:** None
- **Output Requirements:** Prioritized defensive hardening checklist
- **Validation Criteria:** Hardening steps include verification and rollback notes
- **Tool Requirements:** execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CYBER /HARDEN-BASELINE Create local Python service hardening checklist`

# MODE-SOC — SOC & Detection Engineering

## /SOC-TRIAGE
- **Mode:** MODE-SOC
- **Category:** Alert Triage
- **Priority:** 90
- **Description:** Execute structured Tier-1/Tier-2 alert triage separating true malicious activity from benign administrative noise.
- **Required Inputs:** alert_payload
- **Optional Inputs:** asset_context
- **Execution Workflow:**
  1. Validate alert fidelity and source telemetry
  2. Check host, user, parent process, and historical baseline
  3. Classify as True Positive, Benign True Positive, or False Positive with evidence
- **Compatible Commands:** /IOC-CORRELATE, /IR-PLAYBOOK
- **Conflicting Commands:** None
- **Output Requirements:** Structured triage disposition with next actions
- **Validation Criteria:** Disposition backed by observed telemetry fields
- **Tool Requirements:** log_parser, siem_rule_builder
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-SOC /SOC-TRIAGE Triage anomalous PowerShell encoded-command alert on workstation`

## /SIEM-RULE
- **Mode:** MODE-SOC
- **Category:** Detection Engineering
- **Priority:** 91
- **Description:** Author defensive SIEM/Sigma-style detection rules with clear field mappings, false-positive exclusions, and test cases.
- **Required Inputs:** threat_behavior
- **Optional Inputs:** log_source_schema
- **Execution Workflow:**
  1. Define behavioral detection logic over brittle static hashes
  2. Document required log fields and benign edge exclusions
  3. Supply synthetic positive and negative validation events
- **Compatible Commands:** /MITRE-MAP, /ALERT-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Detection rule spec with test events
- **Validation Criteria:** Both positive trigger and benign non-trigger verified
- **Tool Requirements:** siem_rule_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /SIEM-RULE Design detection rule for suspicious scheduled-task creation`

## /IR-PLAYBOOK
- **Mode:** MODE-SOC
- **Category:** Incident Response
- **Priority:** 92
- **Description:** Generate an authorized incident response playbook covering preparation, containment, eradication, recovery, and evidence preservation.
- **Required Inputs:** incident_category
- **Optional Inputs:** environment_type
- **Execution Workflow:**
  1. Define severity triggers and escalation contacts
  2. Sequence evidence preservation before destructive remediation
  3. Require explicit human approval for host/account isolation
- **Compatible Commands:** /CONTAIN-PLAN, /CHAIN-CUSTODY
- **Conflicting Commands:** None
- **Output Requirements:** Step-by-step IR playbook with authorization gates
- **Validation Criteria:** Evidence preservation precedes containment mutations
- **Tool Requirements:** ir_playbook_template
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /IR-PLAYBOOK Build incident response playbook for suspected credential leakage`

## /LOG-COVERAGE
- **Mode:** MODE-SOC
- **Category:** Telemetry Audit
- **Priority:** 84
- **Description:** Audit logging pipelines across endpoints, identity providers, cloud, and network to identify critical detection blind spots.
- **Required Inputs:** available_log_sources
- **Optional Inputs:** priority_threats
- **Execution Workflow:**
  1. Map current telemetry fields against threat-detection needs
  2. Identify missing process, auth, DNS, or audit logs
  3. Prioritize high-ROI logging upgrades
- **Compatible Commands:** /MITRE-MAP, /OBSERVE-STACK
- **Conflicting Commands:** None
- **Output Requirements:** Telemetry coverage and blind-spot matrix
- **Validation Criteria:** Gaps tied directly to unobservable attack stages
- **Tool Requirements:** log_parser
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-SOC /LOG-COVERAGE Assess Windows and Python app log coverage for auth-abuse detection`

## /IOC-CORRELATE
- **Mode:** MODE-SOC
- **Category:** Indicator Correlation
- **Priority:** 83
- **Description:** Safely correlate observed IPs, domains, hashes, and user-agents across authorized logs while accounting for shared CDN/cloud noise.
- **Required Inputs:** observed_indicators
- **Optional Inputs:** log_dataset
- **Execution Workflow:**
  1. Normalize indicator formats and defang external URLs in reports
  2. Search across authorized telemetry windows
  3. Distinguish shared infrastructure from unique attribution
- **Compatible Commands:** /SOC-TRIAGE, /TIMELINE-BUILD
- **Conflicting Commands:** None
- **Output Requirements:** Defanged IOC correlation summary
- **Validation Criteria:** External IOCs defanged; shared infrastructure caveats noted
- **Tool Requirements:** log_parser
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-SOC /IOC-CORRELATE Correlate anomalous auth IP addresses across VPN and app logs`

## /ALERT-TUNE
- **Mode:** MODE-SOC
- **Category:** Signal Optimization
- **Priority:** 82
- **Description:** Reduce false-positive alert fatigue through scoped allowlists, entity grouping, and behavioral thresholding without blinding recall.
- **Required Inputs:** noisy_rule_and_samples
- **Optional Inputs:** benign_patterns
- **Execution Workflow:**
  1. Analyze top false-positive drivers
  2. Add narrow contextual exclusions rather than broad bypasses
  3. Verify true-positive test cases still fire
- **Compatible Commands:** /SIEM-RULE, /SYSTEMS-DYNAMICS
- **Conflicting Commands:** None
- **Output Requirements:** Tuned rule diff and recall-preservation check
- **Validation Criteria:** Broad blind exclusions avoided
- **Tool Requirements:** siem_rule_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /ALERT-TUNE Tune noisy failed-login brute-force rule for CI service accounts`

## /MITRE-MAP
- **Mode:** MODE-SOC
- **Category:** Threat Coverage
- **Priority:** 81
- **Description:** Map defensive detections, logs, and control gaps accurately to MITRE ATT&CK tactics and techniques.
- **Required Inputs:** detections_or_scenario
- **Optional Inputs:** platform
- **Execution Workflow:**
  1. Match observed behaviors to specific techniques/sub-techniques
  2. Rate current detection coverage (None/Partial/Full)
  3. Identify unmonitored adjacent techniques
- **Compatible Commands:** /SIEM-RULE, /LOG-COVERAGE
- **Conflicting Commands:** None
- **Output Requirements:** ATT&CK coverage heatmap table
- **Validation Criteria:** Technique IDs accurately matched to behavior
- **Tool Requirements:** mitre_mapper
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /MITRE-MAP Map current SOC ruleset coverage for credential access and persistence`

## /CONTAIN-PLAN
- **Mode:** MODE-SOC
- **Category:** Containment
- **Priority:** 89
- **Description:** Recommend proportional, reversible containment actions with explicit blast-radius analysis and confirmation checkpoints.
- **Required Inputs:** active_incident_scope
- **Optional Inputs:** critical_services
- **Execution Workflow:**
  1. Evaluate business impact of account disable vs host isolation vs token revoke
  2. Sequence least-disruptive effective containment first
  3. Require explicit operator confirmation before execution
- **Compatible Commands:** /IR-PLAYBOOK, /ROLLBACK-SAFE
- **Conflicting Commands:** None
- **Output Requirements:** Phased containment decision matrix
- **Validation Criteria:** Approval gates explicitly placed on disruptive actions
- **Tool Requirements:** ir_playbook_template
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /CONTAIN-PLAN Plan staged containment for compromised developer API token`

## /THREAT-HUNT
- **Mode:** MODE-SOC
- **Category:** Proactive Hunting
- **Priority:** 80
- **Description:** Design hypothesis-driven defensive threat hunts across authorized historical telemetry to uncover stealthy persistence or anomalies.
- **Required Inputs:** hunt_hypothesis
- **Optional Inputs:** telemetry_sources
- **Execution Workflow:**
  1. Formulate behavioral hunt hypothesis from TTPs
  2. Write read-only queries targeting rare parent-child or persistence patterns
  3. Convert validated hunt logic into permanent SIEM rules
- **Compatible Commands:** /HYPOTHESIS-TEST, /SIEM-RULE
- **Conflicting Commands:** None
- **Output Requirements:** Read-only threat hunt plan and promotion criteria
- **Validation Criteria:** Queries are strictly read-only and hypothesis-backed
- **Tool Requirements:** siem_rule_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /THREAT-HUNT Design threat hunt for rare outbound connections from Python worker hosts`

## /SHIFT-HANDOVER
- **Mode:** MODE-SOC
- **Category:** Operations Continuity
- **Priority:** 75
- **Description:** Summarize active alerts, escalated incidents, suppressed noisy rules, and pending analyst actions for clean SOC shift transitions.
- **Required Inputs:** shift_logs
- **Optional Inputs:** incoming_team
- **Execution Workflow:**
  1. List open P1/P2 incidents with current owner and status
  2. Document temporary rule suppressions with expiry times
  3. Highlight expected maintenance windows
- **Compatible Commands:** /HANDOFF-PACK, /SOC-TRIAGE
- **Conflicting Commands:** None
- **Output Requirements:** Structured SOC shift handover brief
- **Validation Criteria:** No temporary suppression left without expiry/reason
- **Tool Requirements:** report_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-SOC /SHIFT-HANDOVER Generate end-of-shift summary of active triage queues`

# MODE-FORENSICS — Digital Forensics & Artifact Analyst

## /CHAIN-CUSTODY
- **Mode:** MODE-FORENSICS
- **Category:** Evidence Integrity
- **Priority:** 94
- **Description:** Define read-only evidence acquisition, SHA-256 hashing, timestamping, and tamper-evident chain-of-custody documentation.
- **Required Inputs:** evidence_items
- **Optional Inputs:** custodian
- **Execution Workflow:**
  1. Record acquisition source, UTC timestamp, and collector identity
  2. Compute and verify cryptographic hashes (SHA-256)
  3. Document every transfer or read-only copy
- **Compatible Commands:** /FORENSIC-REPORT, /DISK-ARTIFACTS
- **Conflicting Commands:** None
- **Output Requirements:** Chain-of-custody ledger with hash verification fields
- **Validation Criteria:** Read-only handling and hash verification enforced
- **Tool Requirements:** hash_verifier
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /CHAIN-CUSTODY Document evidence acquisition and SHA-256 hashing for incident logs`

## /DISK-ARTIFACTS
- **Mode:** MODE-FORENSICS
- **Category:** Host Forensics
- **Priority:** 86
- **Description:** Plan read-only triage of filesystem timestamps, deleted-file metadata, autoruns, and OS artifacts without altering target media.
- **Required Inputs:** os_platform
- **Optional Inputs:** artifact_scope
- **Execution Workflow:**
  1. Work strictly on verified read-only copies/images
  2. Prioritize high-volatility and execution/persistence artifacts
  3. Cross-check MACB timestamps for anomalies
- **Compatible Commands:** /CHAIN-CUSTODY, /PERSIST-CHECK, /SUPER-TIMELINE
- **Conflicting Commands:** None
- **Output Requirements:** Read-only disk artifact collection and analysis checklist
- **Validation Criteria:** Zero write operations against source evidence
- **Tool Requirements:** document_reader
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /DISK-ARTIFACTS List priority read-only Windows forensic artifacts for execution triage`

## /MEM-TRIAGE
- **Mode:** MODE-FORENSICS
- **Category:** Memory Forensics
- **Priority:** 85
- **Description:** Analyze volatile memory capture plans for anomalous process trees, unbacked executable regions, and network sockets.
- **Required Inputs:** memory_capture_meta
- **Optional Inputs:** os_profile
- **Execution Workflow:**
  1. Verify capture integrity hash before analysis
  2. Inspect process parent-child anomalies and hidden handles
  3. Correlate memory artifacts with disk and network logs
- **Compatible Commands:** /CHAIN-CUSTODY, /SUPER-TIMELINE
- **Conflicting Commands:** None
- **Output Requirements:** Volatile memory triage workflow and indicator checklist
- **Validation Criteria:** Process tree anomalies mapped to exact artifact commands
- **Tool Requirements:** document_reader
- **Permission Requirements:** none
- **Example Usage:** `/MODE-FORENSICS /MEM-TRIAGE Outline Volatility-style triage steps for suspicious worker process`

## /SUPER-TIMELINE
- **Mode:** MODE-FORENSICS
- **Category:** Timeline Fusion
- **Priority:** 88
- **Description:** Merge filesystem, event-log, browser, and network timestamps into one normalized forensic timeline.
- **Required Inputs:** artifact_sources
- **Optional Inputs:** clock_skew_notes
- **Execution Workflow:**
  1. Adjust all sources for recorded clock skew to UTC
  2. Merge events while preserving original source provenance
  3. Highlight clusters around initial access and persistence
- **Compatible Commands:** /TIMELINE-BUILD, /LOG-TAMPER
- **Conflicting Commands:** None
- **Output Requirements:** Unified multi-source forensic timeline
- **Validation Criteria:** Clock skew and source provenance preserved per row
- **Tool Requirements:** timeline_builder
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /SUPER-TIMELINE Correlate Windows Security logs with filesystem creation timestamps`

## /MALWARE-SANDBOX
- **Mode:** MODE-FORENSICS
- **Category:** Safe Malware Analysis
- **Priority:** 92
- **Description:** Establish isolated, air-gapped static and dynamic malware inspection procedures preventing accidental host execution.
- **Required Inputs:** sample_metadata
- **Optional Inputs:** sandbox_environment
- **Execution Workflow:**
  1. Confirm sample isolation and snapshot availability
  2. Perform static inspection (hashes, headers, strings, imports) first
  3. Observe behavior only in instrumented isolated VM without host bridges
- **Compatible Commands:** /BINARY-STRINGS, /CHAIN-CUSTODY
- **Conflicting Commands:** None
- **Output Requirements:** Isolated sandbox analysis protocol and safety checklist
- **Validation Criteria:** Strict isolation invariants verified before any dynamic run
- **Tool Requirements:** static_binary_inspector
- **Permission Requirements:** none
- **Example Usage:** `/MODE-FORENSICS /MALWARE-SANDBOX Define safe static-first analysis workflow for suspicious Python wheel`

## /PCAP-FORENSICS
- **Mode:** MODE-FORENSICS
- **Category:** Network Forensics
- **Priority:** 84
- **Description:** Perform read-only inspection of packet captures for anomalous DNS, TLS SNI/JA3 metadata, beaconing, and data transfers.
- **Required Inputs:** pcap_metadata_or_summary
- **Optional Inputs:** time_window
- **Execution Workflow:**
  1. Profile top talkers, protocols, and unusual ports
  2. Inspect DNS query patterns and TLS handshake metadata
  3. Quantify byte asymmetry without fabricating uninspected payloads
- **Compatible Commands:** /NET-BASELINE, /SUPER-TIMELINE
- **Conflicting Commands:** None
- **Output Requirements:** PCAP forensic protocol and anomaly summary
- **Validation Criteria:** Encrypted payload limits respected honestly
- **Tool Requirements:** pcap_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /PCAP-FORENSICS Analyze summarized PCAP flows for periodic beaconing indicators`

## /LOG-TAMPER
- **Mode:** MODE-FORENSICS
- **Category:** Anti-Forensics Detection
- **Priority:** 87
- **Description:** Detect evidence of log clearing, service stopping, timestamp stomping, or shadow-copy deletion.
- **Required Inputs:** system_logs
- **Optional Inputs:** filesystem_timestamps
- **Execution Workflow:**
  1. Check for event-ID sequence gaps and log-service restarts
  2. Compare $STANDARD_INFORMATION vs $FILE_NAME or cross-log timestamps
  3. Flag unexplained silent intervals
- **Compatible Commands:** /SUPER-TIMELINE, /LOG-COVERAGE
- **Conflicting Commands:** None
- **Output Requirements:** Tampering indicator and sequence-gap report
- **Validation Criteria:** Sequence gaps distinguished from benign log rotation
- **Tool Requirements:** log_parser
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /LOG-TAMPER Check Windows Security and Sysmon logs for clearing or gap indicators`

## /BINARY-STRINGS
- **Mode:** MODE-FORENSICS
- **Category:** Static Binary Inspection
- **Priority:** 85
- **Description:** Conduct non-executing static inspection of PE/ELF/script artifacts covering hashes, imports, entropy, and embedded indicators.
- **Required Inputs:** artifact_path_or_metadata
- **Optional Inputs:** target_format
- **Execution Workflow:**
  1. Compute cryptographic hashes without executing binary
  2. Inspect headers, imported APIs, section entropy, and readable strings
  3. Flag obfuscation or unexpected network/process APIs
- **Compatible Commands:** /MALWARE-SANDBOX, /CHAIN-CUSTODY
- **Conflicting Commands:** None
- **Output Requirements:** Non-destructive static inspection summary
- **Validation Criteria:** Zero execution of target artifact
- **Tool Requirements:** static_binary_inspector
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /BINARY-STRINGS Perform static string and import review on suspicious executable`

## /PERSIST-CHECK
- **Mode:** MODE-FORENSICS
- **Category:** Persistence Audit
- **Priority:** 83
- **Description:** Audit OS startup locations, services, scheduled tasks, cron jobs, and shell profiles for unauthorized persistence.
- **Required Inputs:** os_platform
- **Optional Inputs:** authorized_baseline
- **Execution Workflow:**
  1. Enumerate standard persistence locations per OS
  2. Compare binaries, signers, and paths against known-good baseline
  3. Flag unsigned or temp-directory-backed persistence entries
- **Compatible Commands:** /DISK-ARTIFACTS, /HARDEN-BASELINE
- **Conflicting Commands:** None
- **Output Requirements:** Persistence audit checklist and anomaly flags
- **Validation Criteria:** All persistence vectors covered per target OS
- **Tool Requirements:** document_reader
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-FORENSICS /PERSIST-CHECK Audit Windows scheduled tasks and startup folders against baseline`

## /FORENSIC-REPORT
- **Mode:** MODE-FORENSICS
- **Category:** Forensic Reporting
- **Priority:** 88
- **Description:** Compile an objective, audit-ready forensic report linking every conclusion to hashes, timestamps, and observed artifacts.
- **Required Inputs:** forensic_findings
- **Optional Inputs:** custody_log
- **Execution Workflow:**
  1. Separate confirmed artifact facts from analytical hypotheses
  2. Include exact SHA-256 hashes and UTC timestamps
  3. Document scope, tools used, and investigative limitations
- **Compatible Commands:** /CHAIN-CUSTODY, /EVIDENCE-MATRIX, /FINAL-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Audit-ready Markdown/JSON forensic report
- **Validation Criteria:** Every finding linked to verifiable artifact reference
- **Tool Requirements:** report_generator, verification_engine
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-FORENSICS /FORENSIC-REPORT Compile final forensic investigation summary with evidence hashes`

# MODE-NETWORK — Network Security & Infrastructure

## /NET-TOPOLOGY
- **Mode:** MODE-NETWORK
- **Category:** Network Architecture
- **Priority:** 86
- **Description:** Design segmented network topologies with VLANs, subnet allocation, routing boundaries, and redundant transit paths.
- **Required Inputs:** connectivity_requirements
- **Optional Inputs:** site_count, trust_zones
- **Execution Workflow:**
  1. Group workloads into trust tiers (DMZ, app, data, management)
  2. Allocate non-overlapping CIDR blocks
  3. Eliminate single points of failure in routing
- **Compatible Commands:** /ZERO-TRUST-NET, /FW-AUDIT, /DIAGRAM-SPEC
- **Conflicting Commands:** None
- **Output Requirements:** Segmented network topology & CIDR plan
- **Validation Criteria:** No overlapping subnets or flat unrestricted trust zones
- **Tool Requirements:** topology_mapper, diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /NET-TOPOLOGY Design segmented VPC and on-prem management network topology`

## /FW-AUDIT
- **Mode:** MODE-NETWORK
- **Category:** Firewall Review
- **Priority:** 90
- **Description:** Audit firewall and security-group ACLs for overly permissive Any/Any rules, shadowed rules, and exposed management ports.
- **Required Inputs:** firewall_rules
- **Optional Inputs:** intended_policy
- **Execution Workflow:**
  1. Flag 0.0.0.0/0 ingress on management or database ports
  2. Detect shadowed or unreachable rules due to ordering
  3. Recommend least-privilege port/CIDR tightening
- **Compatible Commands:** /ZERO-TRUST-NET, /EGRESS-CONTROL
- **Conflicting Commands:** None
- **Output Requirements:** Firewall ACL audit findings and tightened rule diff
- **Validation Criteria:** Management ports restricted to bastion/VPN/ZTNA
- **Tool Requirements:** acl_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-NETWORK /FW-AUDIT Audit cloud security groups and host firewall rules for over-exposure`

## /ZERO-TRUST-NET
- **Mode:** MODE-NETWORK
- **Category:** Zero Trust
- **Priority:** 88
- **Description:** Design identity-aware microsegmentation replacing implicit perimeter trust with authenticated, encrypted service-to-service access.
- **Required Inputs:** workload_map
- **Optional Inputs:** identity_provider
- **Execution Workflow:**
  1. Eliminate implicit trust based solely on IP subnet
  2. Enforce mTLS or identity-aware proxy per service flow
  3. Require device/identity posture for admin planes
- **Compatible Commands:** /NET-TOPOLOGY, /AUTH-REVIEW
- **Conflicting Commands:** None
- **Output Requirements:** Zero-trust microsegmentation blueprint
- **Validation Criteria:** East-west lateral movement paths explicitly constrained
- **Tool Requirements:** topology_mapper
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /ZERO-TRUST-NET Design zero-trust service-to-service access policy for microservices`

## /DNS-HARDEN
- **Mode:** MODE-NETWORK
- **Category:** DNS Security
- **Priority:** 80
- **Description:** Review DNS architecture for DNSSEC, split-horizon isolation, sinkholing, and prevention of unauthorized recursive resolvers.
- **Required Inputs:** dns_architecture
- **Optional Inputs:** external_domains
- **Execution Workflow:**
  1. Separate internal-only zones from public authoritative DNS
  2. Audit DNSSEC, CAA records, and resolver egress controls
  3. Enable DNS query logging for SOC visibility
- **Compatible Commands:** /EGRESS-CONTROL, /LOG-COVERAGE
- **Conflicting Commands:** None
- **Output Requirements:** DNS hardening checklist and record recommendations
- **Validation Criteria:** Internal zones isolated from public leakage
- **Tool Requirements:** acl_analyzer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /DNS-HARDEN Audit corporate DNS resolver and public domain security records`

## /TLS-AUDIT
- **Mode:** MODE-NETWORK
- **Category:** Transport Security
- **Priority:** 87
- **Description:** Audit TLS versions, cipher suites, certificate chains, HSTS, and automated renewal pipelines.
- **Required Inputs:** tls_config
- **Optional Inputs:** compatibility_targets
- **Execution Workflow:**
  1. Enforce TLS 1.2+ (prefer TLS 1.3) and AEAD PFS ciphers
  2. Flag weak RSA <2048, SHA-1, or manual cert expiry risks
  3. Verify full chain and hostname validation
- **Compatible Commands:** /CRYPTO-CHECK, /HARDEN-BASELINE
- **Conflicting Commands:** None
- **Output Requirements:** TLS posture audit and config hardening diff
- **Validation Criteria:** Deprecated SSL/TLS <=1.1 and weak ciphers removed
- **Tool Requirements:** tls_inspector, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-NETWORK /TLS-AUDIT Audit Nginx TLS configuration for cipher strength and HSTS`

## /LATENCY-DIAG
- **Mode:** MODE-NETWORK
- **Category:** Performance Diagnostics
- **Priority:** 82
- **Description:** Diagnose network latency, packet loss, DNS stalls, TCP retransmissions, and MTU blackholes systematically.
- **Required Inputs:** network_symptom
- **Optional Inputs:** path_segments
- **Execution Workflow:**
  1. Isolate DNS vs TCP handshake vs TLS vs app TTFB delays
  2. Check MTU/fragmentation and asymmetric routing
  3. Define non-intrusive measurement steps
- **Compatible Commands:** /ROOT-CAUSE, /NET-BASELINE
- **Conflicting Commands:** None
- **Output Requirements:** Layer-by-layer network latency diagnostic tree
- **Validation Criteria:** Separates transport delay from application processing
- **Tool Requirements:** diagnostic_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /LATENCY-DIAG Diagnose intermittent 3-second API connection stalls across regions`

## /BGP-RESILIENCE
- **Mode:** MODE-NETWORK
- **Category:** Routing Resilience
- **Priority:** 76
- **Description:** Review multi-homed routing redundancy, RPKI/ROA filtering, prefix limits, and failover convergence behavior.
- **Required Inputs:** routing_design
- **Optional Inputs:** isp_links
- **Execution Workflow:**
  1. Verify dual-homed non-shared physical/logical paths
  2. Check RPKI route-origin validation and bogon/prefix filters
  3. Test symmetric failover and graceful-restart behavior
- **Compatible Commands:** /NET-TOPOLOGY, /DR-BLUEPRINT
- **Conflicting Commands:** None
- **Output Requirements:** Routing resilience and prefix-security checklist
- **Validation Criteria:** Single-carrier and route-leak risks mitigated
- **Tool Requirements:** topology_mapper
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /BGP-RESILIENCE Review dual-ISP edge routing resilience and prefix filtering`

## /WIFI-HARDEN
- **Mode:** MODE-NETWORK
- **Category:** Wireless Security
- **Priority:** 75
- **Description:** Design segmented enterprise wireless architectures using WPA3/802.1X RADIUS, client isolation, and guest VLAN separation.
- **Required Inputs:** wireless_requirements
- **Optional Inputs:** user_groups
- **Execution Workflow:**
  1. Separate corporate 802.1X, IoT, and guest networks
  2. Enable client isolation on guest/untrusted SSIDs
  3. Ensure rogue-AP detection and strong RADIUS TLS certs
- **Compatible Commands:** /ZERO-TRUST-NET, /FW-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Hardened wireless segmentation blueprint
- **Validation Criteria:** No shared PSK for privileged corporate access
- **Tool Requirements:** topology_mapper
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /WIFI-HARDEN Design segmented Wi-Fi architecture for office, lab, and guest traffic`

## /EGRESS-CONTROL
- **Mode:** MODE-NETWORK
- **Category:** Egress Defense
- **Priority:** 84
- **Description:** Restrict outbound server and sandbox traffic via domain allowlists, proxies, and metadata-service blocks to curb C2 and exfiltration.
- **Required Inputs:** workload_egress_needs
- **Optional Inputs:** cloud_or_local
- **Execution Workflow:**
  1. Inventory legitimate outbound destinations per workload
  2. Block direct arbitrary internet egress from sensitive tiers
  3. Protect cloud IMDSv2/metadata endpoints from SSRF
- **Compatible Commands:** /FW-AUDIT, /DNS-HARDEN, /CLOUD-POSTURE
- **Conflicting Commands:** None
- **Output Requirements:** Egress allowlist policy and metadata protection plan
- **Validation Criteria:** Arbitrary outbound internet blocked on restricted tiers
- **Tool Requirements:** acl_analyzer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /EGRESS-CONTROL Design outbound proxy allowlist for production worker nodes`

## /NET-BASELINE
- **Mode:** MODE-NETWORK
- **Category:** Traffic Baselining
- **Priority:** 78
- **Description:** Establish normal East-West and North-South flow baselines so anomalous ports, volumes, or destinations surface quickly.
- **Required Inputs:** flow_summaries
- **Optional Inputs:** service_inventory
- **Execution Workflow:**
  1. Map expected service-to-service port/protocol pairs
  2. Quantify typical hourly volume and DNS patterns
  3. Define anomaly thresholds for SOC alerting
- **Compatible Commands:** /LOG-COVERAGE, /THREAT-HUNT
- **Conflicting Commands:** None
- **Output Requirements:** Expected network flow baseline matrix
- **Validation Criteria:** Authorized flows distinguished from anomalous spikes
- **Tool Requirements:** topology_mapper
- **Permission Requirements:** none
- **Example Usage:** `/MODE-NETWORK /NET-BASELINE Document expected East-West flow baseline for 3-tier app`

# MODE-CLOUD — Cloud Security & Architecture

## /CLOUD-ARCH
- **Mode:** MODE-CLOUD
- **Category:** Cloud Architecture
- **Priority:** 89
- **Description:** Design multi-AZ, fault-isolated cloud landing zones and workload architectures balancing resilience, security, and cost.
- **Required Inputs:** workload_specs
- **Optional Inputs:** cloud_provider, compliance_scope
- **Execution Workflow:**
  1. Separate accounts/projects by environment (dev/stage/prod)
  2. Distribute stateless compute and managed DBs across AZs
  3. Embed logging, IAM boundaries, and backup policies from day one
- **Compatible Commands:** /IAM-LEAST-PRIV, /DR-BLUEPRINT, /CLOUD-COST
- **Conflicting Commands:** None
- **Output Requirements:** Multi-account/AZ cloud reference architecture
- **Validation Criteria:** Environment isolation and AZ redundancy verified
- **Tool Requirements:** diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CLOUD /CLOUD-ARCH Design AWS/GCP multi-AZ architecture for SaaS API and worker tier`

## /IAM-LEAST-PRIV
- **Mode:** MODE-CLOUD
- **Category:** Cloud Identity
- **Priority:** 94
- **Description:** Audit cloud IAM roles and policies to remove wildcard (`*`) actions/resources, enforce MFA/SSO, and scope service roles tightly.
- **Required Inputs:** iam_policies
- **Optional Inputs:** service_requirements
- **Execution Workflow:**
  1. Identify AdministratorAccess, `*:*`, and PassRole wildcards
  2. Scope permissions to exact resource ARNs and required actions
  3. Add condition keys (MFA, VPC/Org, encryption)
- **Compatible Commands:** /AUTH-REVIEW, /CLOUD-POSTURE
- **Conflicting Commands:** None
- **Output Requirements:** Least-privilege IAM policy diff and risk findings
- **Validation Criteria:** Wildcard admin privileges eliminated from workload roles
- **Tool Requirements:** iam_analyzer, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CLOUD /IAM-LEAST-PRIV Audit Terraform IAM policy JSON and replace wildcard S3/KMS actions`

## /IAC-REVIEW
- **Mode:** MODE-CLOUD
- **Category:** Infrastructure as Code
- **Priority:** 91
- **Description:** Audit Terraform, OpenTofu, CloudFormation, or Bicep modules for security misconfigurations, state locking, and drift risks.
- **Required Inputs:** iac_files
- **Optional Inputs:** target_cloud
- **Execution Workflow:**
  1. Check remote encrypted state backend and locking
  2. Scan resources for public exposure, unencrypted storage, and hardcodes
  3. Verify modular parameterization and plan-before-apply gates
- **Compatible Commands:** /SECURITY-AUDIT, /STORAGE-LOCK, /DEVSECOPS-GATE
- **Conflicting Commands:** None
- **Output Requirements:** IaC security and state-hygiene review
- **Validation Criteria:** Zero unencrypted state or hardcoded secrets in IaC
- **Tool Requirements:** iac_scanner, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CLOUD /IAC-REVIEW Review Terraform modules for public buckets, open SGs, and state locking`

## /K8S-HARDEN
- **Mode:** MODE-CLOUD
- **Category:** Container Orchestration
- **Priority:** 89
- **Description:** Harden Kubernetes clusters with Pod Security Standards, non-root containers, RBAC scoping, NetworkPolicies, and secret encryption.
- **Required Inputs:** k8s_manifests
- **Optional Inputs:** cluster_version
- **Execution Workflow:**
  1. Block privileged pods, hostPath, and hostNetwork
  2. Enforce drop-ALL capabilities and readOnlyRootFilesystem
  3. Add default-deny NetworkPolicies and minimal ServiceAccount RBAC
- **Compatible Commands:** /CONTAINER-HARDEN, /ZERO-TRUST-NET
- **Conflicting Commands:** None
- **Output Requirements:** Hardened Kubernetes manifest diffs
- **Validation Criteria:** Privileged escalations and default-allow pod traffic blocked
- **Tool Requirements:** k8s_auditor, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CLOUD /K8S-HARDEN Harden deployment.yaml and add namespace default-deny NetworkPolicy`

## /CLOUD-COST
- **Mode:** MODE-CLOUD
- **Category:** FinOps
- **Priority:** 79
- **Description:** Optimize cloud compute, storage tiers, idle resources, and cross-AZ/egress charges without degrading reliability SLOs.
- **Required Inputs:** resource_inventory
- **Optional Inputs:** slo_constraints
- **Execution Workflow:**
  1. Identify idle compute, unattached volumes, and oversized instances
  2. Apply storage lifecycle tiering and reserved/spot fit for stateless jobs
  3. Watch hidden cross-AZ data-transfer costs
- **Compatible Commands:** /CLOUD-ARCH, /SCALE-DESIGN
- **Conflicting Commands:** None
- **Output Requirements:** Prioritized FinOps savings plan with SLO risk notes
- **Validation Criteria:** Savings recommendations preserve HA and RTO/RPO targets
- **Tool Requirements:** cost_estimator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CLOUD /CLOUD-COST Audit cloud architecture to cut idle GPU and NAT-gateway egress costs`

## /DR-BLUEPRINT
- **Mode:** MODE-CLOUD
- **Category:** Disaster Recovery
- **Priority:** 86
- **Description:** Design backup, cross-region replication, immutable snapshots, and tested restore runbooks aligned to concrete RTO and RPO targets.
- **Required Inputs:** rto_rpo_targets
- **Optional Inputs:** data_stores
- **Execution Workflow:**
  1. Select backup/replication pattern matching RTO/RPO
  2. Protect backups with immutable locks against ransomware/accidental delete
  3. Define periodic automated restore-verification drills
- **Compatible Commands:** /CLOUD-ARCH, /ROLLBACK-SAFE
- **Conflicting Commands:** None
- **Output Requirements:** RTO/RPO disaster recovery blueprint and restore drill checklist
- **Validation Criteria:** Backups immutable and restore procedure testable
- **Tool Requirements:** execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CLOUD /DR-BLUEPRINT Design 15-min RPO / 1-hour RTO DR plan for primary Postgres and object store`

## /STORAGE-LOCK
- **Mode:** MODE-CLOUD
- **Category:** Data Protection
- **Priority:** 88
- **Description:** Harden cloud object storage (S3/GCS/Blob) with public-access blocks, KMS encryption, versioning, access logs, and lifecycle rules.
- **Required Inputs:** storage_configs
- **Optional Inputs:** data_classification
- **Execution Workflow:**
  1. Enable account- and bucket-level Block Public Access
  2. Enforce TLS-only transport and KMS CMK encryption
  3. Enable versioning and server-access/object audit logging
- **Compatible Commands:** /IAC-REVIEW, /PRIVACY-DPIA
- **Conflicting Commands:** None
- **Output Requirements:** Hardened storage policy checklist
- **Validation Criteria:** Public ACLs and unencrypted HTTP access denied
- **Tool Requirements:** iac_scanner
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CLOUD /STORAGE-LOCK Harden object-storage bucket configuration for sensitive forensic artifacts`

## /SECRETS-VAULT
- **Mode:** MODE-CLOUD
- **Category:** Secrets Management
- **Priority:** 90
- **Description:** Architect centralized secret storage, KMS envelope encryption, automated rotation, and short-lived workload identity injection.
- **Required Inputs:** secret_inventory
- **Optional Inputs:** runtime_platform
- **Execution Workflow:**
  1. Replace static long-lived API keys with OIDC/workload identity where supported
  2. Store remaining secrets in KMS-backed Secrets Manager/Vault
  3. Define zero-downtime secret rotation schedules
- **Compatible Commands:** /SECRET-SCAN, /CRYPTO-CHECK
- **Conflicting Commands:** None
- **Output Requirements:** Secrets management and rotation architecture
- **Validation Criteria:** Zero static secrets in code, env files, or container images
- **Tool Requirements:** execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CLOUD /SECRETS-VAULT Replace static DB passwords with short-lived IAM/Vault credentials`

## /CLOUD-POSTURE
- **Mode:** MODE-CLOUD
- **Category:** CSPM Review
- **Priority:** 85
- **Description:** Evaluate overall cloud security posture across identity, network exposure, logging (CloudTrail/Audit), and encryption baselines.
- **Required Inputs:** cloud_config_summary
- **Optional Inputs:** compliance_baseline
- **Execution Workflow:**
  1. Verify immutable audit logging enabled across all regions
  2. Check for public endpoints, unencrypted volumes, and stale keys
  3. Rank posture gaps by blast radius
- **Compatible Commands:** /IAM-LEAST-PRIV, /STORAGE-LOCK, /FW-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Cloud posture scorecard and remediation roadmap
- **Validation Criteria:** Multi-region audit logging and root/org guardrails verified
- **Tool Requirements:** iac_scanner, iam_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CLOUD /CLOUD-POSTURE Assess cloud account baseline posture prior to production launch`

## /SERVERLESS-SEC
- **Mode:** MODE-CLOUD
- **Category:** Serverless Security
- **Priority:** 78
- **Description:** Harden serverless functions (Lambda/Cloud Functions) with per-function IAM roles, event schema validation, and concurrency caps.
- **Required Inputs:** function_specs
- **Optional Inputs:** event_triggers
- **Execution Workflow:**
  1. Ensure one minimal IAM role per function instead of shared roles
  2. Validate and sanitize untrusted event payloads
  3. Set reserved concurrency and DLQ to curb wallet-exhaustion/loops
- **Compatible Commands:** /IAM-LEAST-PRIV, /INPUT-HARDEN
- **Conflicting Commands:** None
- **Output Requirements:** Serverless security and concurrency checklist
- **Validation Criteria:** Per-function least privilege and recursion guards present
- **Tool Requirements:** code_search, iam_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CLOUD /SERVERLESS-SEC Review webhook-triggered cloud functions for IAM scope and loop risks`

# MODE-DEVOPS — DevSecOps & Site Reliability

## /CICD-PIPELINE
- **Mode:** MODE-DEVOPS
- **Category:** CI/CD Engineering
- **Priority:** 90
- **Description:** Design reproducible CI/CD pipelines with pinned runners/actions, test stages, artifact signing, and gated environment promotions.
- **Required Inputs:** repo_stack
- **Optional Inputs:** deployment_targets
- **Execution Workflow:**
  1. Define deterministic build, lint, unit, and integration stages
  2. Pin action/image digests to prevent upstream tampering
  3. Gate production deploys on passing tests and approvals
- **Compatible Commands:** /DEVSECOPS-GATE, /ENV-PARITY, /BUILD-CACHE
- **Conflicting Commands:** None
- **Output Requirements:** CI/CD pipeline YAML spec and stage gates
- **Validation Criteria:** Pinned dependencies and fail-closed stage transitions
- **Tool Requirements:** pipeline_builder
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-DEVOPS /CICD-PIPELINE Design GitHub Actions CI pipeline for GT-OMNI Python 3.12 repo`

## /DEVSECOPS-GATE
- **Mode:** MODE-DEVOPS
- **Category:** Pipeline Security
- **Priority:** 92
- **Description:** Embed SAST, SCA dependency checks, secret scanning, IaC linting, and container scanning into CI with clear block thresholds.
- **Required Inputs:** pipeline_config
- **Optional Inputs:** risk_policy
- **Execution Workflow:**
  1. Place fast secret/SAST checks on every PR
  2. Block merges on high/critical reachable vulnerabilities or leaked secrets
  3. Emit SARIF/JSON audit reports per build
- **Compatible Commands:** /CICD-PIPELINE, /SECRET-SCAN, /SUPPLY-CHAIN
- **Conflicting Commands:** None
- **Output Requirements:** DevSecOps gate matrix and policy rules
- **Validation Criteria:** Secret leaks and critical failures fail the pipeline closed
- **Tool Requirements:** pipeline_builder, static_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEVOPS /DEVSECOPS-GATE Add SAST, secret scan, and unittest gates to release pipeline`

## /CONTAINER-HARDEN
- **Mode:** MODE-DEVOPS
- **Category:** Container Security
- **Priority:** 88
- **Description:** Harden Dockerfiles using multi-stage builds, minimal/distroless bases, non-root UIDs, pinned digests, and `.dockerignore` hygiene.
- **Required Inputs:** dockerfile_or_app
- **Optional Inputs:** runtime_needs
- **Execution Workflow:**
  1. Use multi-stage build excluding compilers/build secrets from runtime image
  2. Run as explicit non-root user and drop unnecessary tools
  3. Exclude `.env`, `.git`, and tests via `.dockerignore`
- **Compatible Commands:** /K8S-HARDEN, /SECRET-SCAN
- **Conflicting Commands:** None
- **Output Requirements:** Hardened Dockerfile and .dockerignore
- **Validation Criteria:** Non-root user verified; zero secrets baked into layers
- **Tool Requirements:** container_auditor, filesystem_rw
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-DEVOPS /CONTAINER-HARDEN Harden Python 3.12 Dockerfile with multi-stage slim build and non-root user`

## /ENV-PARITY
- **Mode:** MODE-DEVOPS
- **Category:** Reproducibility
- **Priority:** 83
- **Description:** Ensure dev, CI, staging, and production run matching runtime versions, dependency locks, and externalized configs.
- **Required Inputs:** environments
- **Optional Inputs:** config_files
- **Execution Workflow:**
  1. Pin Python/tool versions and lockfiles across all environments
  2. Externalize environment differences into validated env schemas
  3. Eliminate 'works on my machine' undocumented manual steps
- **Compatible Commands:** /REPRODUCE-CHECK, /CONFIG-DRIFT
- **Conflicting Commands:** None
- **Output Requirements:** Environment parity checklist and config contract
- **Validation Criteria:** Zero undocumented local overrides
- **Tool Requirements:** code_search, python_runtime
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEVOPS /ENV-PARITY Align local Windows Python 3.12 env with Linux CI test runner`

## /RELEASE-CANARY
- **Mode:** MODE-DEVOPS
- **Category:** Progressive Delivery
- **Priority:** 82
- **Description:** Design canary, blue-green, and feature-flag rollout plans with automated error-rate rollback triggers.
- **Required Inputs:** service_release
- **Optional Inputs:** traffic_pattern
- **Execution Workflow:**
  1. Define canary traffic slices (e.g., 1% -> 10% -> 50% -> 100%)
  2. Monitor latency, 5xx, and saturation during bake windows
  3. Automate rollback on SLO threshold breach
- **Compatible Commands:** /SLO-BUDGET, /ROLLBACK-SAFE
- **Conflicting Commands:** None
- **Output Requirements:** Progressive rollout and automated rollback spec
- **Validation Criteria:** Bake windows and abort metrics explicitly quantified
- **Tool Requirements:** execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-DEVOPS /RELEASE-CANARY Design canary rollout plan for API v2 router change`

## /SLO-BUDGET
- **Mode:** MODE-DEVOPS
- **Category:** SRE Reliability
- **Priority:** 84
- **Description:** Define user-centric SLIs, realistic SLO targets, error budgets, and multi-window burn-rate alerting policies.
- **Required Inputs:** service_journeys
- **Optional Inputs:** reliability_goals
- **Execution Workflow:**
  1. Select availability and tail-latency SLIs reflecting real user pain
  2. Compute monthly error budget minutes/requests
  3. Tie error-budget exhaustion to feature-freeze vs reliability sprint policy
- **Compatible Commands:** /OBSERVE-STACK, /RELEASE-CANARY
- **Conflicting Commands:** None
- **Output Requirements:** SLI/SLO specification and error-budget policy
- **Validation Criteria:** Alerting tied to burn rate rather than noisy raw spikes
- **Tool Requirements:** slo_calculator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-DEVOPS /SLO-BUDGET Define 99.9% availability and p95 latency SLOs for inference gateway`

## /OBSERVE-STACK
- **Mode:** MODE-DEVOPS
- **Category:** Observability
- **Priority:** 85
- **Description:** Instrument structured JSON logs, RED/USE metrics, distributed traces, and correlation IDs with strict PII/secret redaction.
- **Required Inputs:** application_arch
- **Optional Inputs:** telemetry_backend
- **Execution Workflow:**
  1. Propagate correlation/request IDs across all hops
  2. Redact tokens, passwords, and PII before emitting logs
  3. Instrument latency histograms, error counts, and queue depths
- **Compatible Commands:** /LOG-COVERAGE, /SLO-BUDGET
- **Conflicting Commands:** None
- **Output Requirements:** Telemetry schema and redaction middleware spec
- **Validation Criteria:** Sensitive headers and secrets scrubbed before logging
- **Tool Requirements:** code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-DEVOPS /OBSERVE-STACK Design structured logging and correlation ID spec for GT-OMNI`

## /CHAOS-DRILL
- **Mode:** MODE-DEVOPS
- **Category:** Resilience Testing
- **Priority:** 77
- **Description:** Plan controlled fault-injection game-days with strict blast-radius limits, abort buttons, and measurable resilience hypotheses.
- **Required Inputs:** target_service
- **Optional Inputs:** steady_state_metrics
- **Execution Workflow:**
  1. Define steady-state baseline and abort triggers first
  2. Inject single scoped fault in non-prod or canary slice
  3. Verify graceful degradation and recovery time
- **Compatible Commands:** /DR-BLUEPRINT, /HYPOTHESIS-TEST
- **Conflicting Commands:** None
- **Output Requirements:** Controlled chaos game-day plan with abort criteria
- **Validation Criteria:** Blast radius bounded and manual kill-switch verified
- **Tool Requirements:** experiment_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-DEVOPS /CHAOS-DRILL Design controlled Redis cache-failure game-day drill in staging`

## /RUNBOOK-GEN
- **Mode:** MODE-DEVOPS
- **Category:** Operations
- **Priority:** 81
- **Description:** Write concise, step-by-step operational runbooks with exact diagnostic checks, safe mitigations, and verification commands.
- **Required Inputs:** alert_or_failure_mode
- **Optional Inputs:** system_commands
- **Execution Workflow:**
  1. State alert trigger and immediate user impact
  2. Provide copy-pasteable read-only verification checks first
  3. List safe mitigation and escalation steps
- **Compatible Commands:** /IR-PLAYBOOK, /POSTMORTEM
- **Conflicting Commands:** None
- **Output Requirements:** Actionable on-call Markdown runbook
- **Validation Criteria:** Every command verified against actual system/CLI
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-DEVOPS /RUNBOOK-GEN Create troubleshooting runbook for GT-OMNI config validation failures`

## /BUILD-CACHE
- **Mode:** MODE-DEVOPS
- **Category:** Build Optimization
- **Priority:** 76
- **Description:** Optimize CI/CD and local build times using deterministic layer caching, test sharding, and cache-key hygiene.
- **Required Inputs:** build_pipeline
- **Optional Inputs:** bottleneck_stages
- **Execution Workflow:**
  1. Profile slowest pipeline stages
  2. Key dependency caches strictly on lockfile hashes
  3. Prevent cross-branch cache poisoning between PRs and main
- **Compatible Commands:** /CICD-PIPELINE, /PERF-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Cache-key design and pipeline speedup plan
- **Validation Criteria:** Cache isolation prevents untrusted PR poisoning
- **Tool Requirements:** pipeline_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-DEVOPS /BUILD-CACHE Design safe dependency caching for multi-stage Python CI pipeline`

# MODE-AI — AI Systems & Evaluation Engineer

## /PROMPT-ENGINEER
- **Mode:** MODE-AI
- **Category:** Prompt Architecture
- **Priority:** 93
- **Description:** Craft modular, constraint-enforced system and task prompts with clear role boundaries, refusal rules, and output contracts.
- **Required Inputs:** task_goal
- **Optional Inputs:** model_constraints, output_format
- **Execution Workflow:**
  1. Define explicit role, objective, and non-negotiable safety rules
  2. Separate instructions from untrusted user/retrieved data
  3. Specify concrete output schema and fallback behavior
- **Compatible Commands:** /STRUCT-OUTPUT, /GUARDRAIL-SPEC, /EVAL-HARNESS
- **Conflicting Commands:** None
- **Output Requirements:** Portable structured prompt template
- **Validation Criteria:** Clear boundary between system instructions and untrusted data
- **Tool Requirements:** prompt_assembler
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-AI /PROMPT-ENGINEER Design master activation prompt for GT-OMNI orchestrator`

## /RAG-DESIGN
- **Mode:** MODE-AI
- **Category:** Retrieval Systems
- **Priority:** 90
- **Description:** Design citation-grounded RAG architectures covering semantic/structural chunking, hybrid BM25+dense search, reranking, and provenance.
- **Required Inputs:** corpus_profile
- **Optional Inputs:** latency_budget, accuracy_goals
- **Execution Workflow:**
  1. Choose chunking boundaries preserving document structure
  2. Combine lexical and dense retrieval with cross-encoder reranking
  3. Enforce inline source attribution and abstain on low retrieval score
- **Compatible Commands:** /EVAL-HARNESS, /HALLUCINATION-GUARD
- **Conflicting Commands:** None
- **Output Requirements:** End-to-end RAG architecture and grounding spec
- **Validation Criteria:** Abstention behavior defined when context lacks answer
- **Tool Requirements:** diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /RAG-DESIGN Design hybrid RAG pipeline for technical policy handbooks with strict citations`

## /EVAL-HARNESS
- **Mode:** MODE-AI
- **Category:** AI Evaluation
- **Priority:** 92
- **Description:** Build deterministic golden evaluation suites measuring task accuracy, groundedness, schema compliance, latency, and safe refusals.
- **Required Inputs:** ai_feature
- **Optional Inputs:** test_cases
- **Execution Workflow:**
  1. Curate representative, edge-case, and adversarial prompt sets
  2. Separate deterministic code assertions from rubric-based checks
  3. Track regressions across prompt or model changes
- **Compatible Commands:** /UNIT-TEST-GEN, /AI-RED-TEAM
- **Conflicting Commands:** None
- **Output Requirements:** Evaluation dataset spec and scoring harness
- **Validation Criteria:** Metrics measured on fixed golden set without test leakage
- **Tool Requirements:** eval_harness
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-AI /EVAL-HARNESS Design eval harness for GT-OMNI command-stack intent routing`

## /GUARDRAIL-SPEC
- **Mode:** MODE-AI
- **Category:** AI Safety
- **Priority:** 94
- **Description:** Design defense-in-depth input/output guardrails against prompt injection, indirect data poisoning, PII leakage, and unsafe actions.
- **Required Inputs:** agent_capabilities
- **Optional Inputs:** threat_vectors
- **Execution Workflow:**
  1. Isolate untrusted retrieved text from tool/control plane
  2. Apply deterministic schema/allowlist checks before tool execution
  3. Scrub PII/secrets and require confirmation on sensitive actions
- **Compatible Commands:** /AI-RED-TEAM, /AUTH-REVIEW
- **Conflicting Commands:** None
- **Output Requirements:** Layered guardrail specification and policy rules
- **Validation Criteria:** Control plane protected against untrusted data injection
- **Tool Requirements:** guardrail_tester
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /GUARDRAIL-SPEC Define guardrails preventing slash commands from triggering OS execution`

## /AGENT-WORKFLOW
- **Mode:** MODE-AI
- **Category:** Agentic Systems
- **Priority:** 89
- **Description:** Design stateful multi-step agent workflows with explicit state machines, bounded retries, tool budgets, and human checkpoints.
- **Required Inputs:** workflow_goal
- **Optional Inputs:** available_tools
- **Execution Workflow:**
  1. Define explicit states, transitions, and termination conditions
  2. Bound tool-call loops and token budgets
  3. Place human-in-the-loop approval on irreversible actions
- **Compatible Commands:** /STATE-MACHINE, /ITERATIVE-REFINE
- **Conflicting Commands:** None
- **Output Requirements:** Bounded agent state machine specification
- **Validation Criteria:** Maximum step/iteration limits prevent infinite loops
- **Tool Requirements:** diagram_generator, execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /AGENT-WORKFLOW Design GT-OMNI bounded PLAN->VALIDATE->FIX->RETEST agent loop`

## /CONTEXT-BUDGET
- **Mode:** MODE-AI
- **Category:** Context Management
- **Priority:** 81
- **Description:** Allocate context window budgets across system instructions, tool schemas, retrieved chunks, and history without silent truncation.
- **Required Inputs:** max_context_tokens
- **Optional Inputs:** component_sizes
- **Execution Workflow:**
  1. Reserve fixed headroom for instructions and output tokens
  2. Prioritize high-relevance retrieved snippets over stale chat turns
  3. Detect and warn on budget overflow
- **Compatible Commands:** /CONTEXT-DISTILL, /RAG-DESIGN
- **Conflicting Commands:** None
- **Output Requirements:** Token budget allocation table and pruning rules
- **Validation Criteria:** Output headroom explicitly reserved
- **Tool Requirements:** prompt_assembler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /CONTEXT-BUDGET Allocate 32k context window for multi-document research synthesis`

## /MODEL-SELECT
- **Mode:** MODE-AI
- **Category:** Model Routing
- **Priority:** 80
- **Description:** Select and route workloads across local open-weight or hosted models based on task complexity, privacy, VRAM, and latency.
- **Required Inputs:** task_tiers
- **Optional Inputs:** hardware_or_budget
- **Execution Workflow:**
  1. Match simple classification/extraction to fast small models
  2. Route complex synthesis/coding to higher-capability tiers
  3. Ensure offline fallback when external APIs are unavailable
- **Compatible Commands:** /DUAL-T4, /QUANT-PROFILE
- **Conflicting Commands:** None
- **Output Requirements:** Tiered model-routing matrix
- **Validation Criteria:** Privacy and hardware limits explicitly respected
- **Tool Requirements:** decision_modeler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /MODEL-SELECT Map GT-OMNI tasks across local quantized models vs CPU heuristics`

## /FINE-TUNE-PLAN
- **Mode:** MODE-AI
- **Category:** Model Adaptation
- **Priority:** 79
- **Description:** Assess whether prompting/RAG suffices before planning LoRA/SFT fine-tuning with clean data splits and baseline evals.
- **Required Inputs:** target_behavior
- **Optional Inputs:** dataset_availability
- **Execution Workflow:**
  1. Benchmark prompt+RAG baseline first
  2. Curate deduplicated, license-clean, contamination-free training data
  3. Define held-out eval metrics and Dual-T4 LoRA feasibility
- **Compatible Commands:** /EVAL-HARNESS, /DUAL-T4, /CONFOUNDER-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Fine-tuning feasibility and LoRA training blueprint
- **Validation Criteria:** Prompt/RAG baseline established before fine-tuning
- **Tool Requirements:** experiment_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /FINE-TUNE-PLAN Evaluate QLoRA feasibility on Kaggle Dual-T4 for structured command routing`

## /STRUCT-OUTPUT
- **Mode:** MODE-AI
- **Category:** Structured Generation
- **Priority:** 87
- **Description:** Enforce deterministic JSON/enum/schema outputs with post-parse validation and constrained retry repair.
- **Required Inputs:** target_schema
- **Optional Inputs:** error_policy
- **Execution Workflow:**
  1. Embed exact JSON Schema and field constraints in prompt
  2. Validate output strictly in Python post-generation
  3. Fail cleanly or run bounded schema-repair pass on invalid syntax
- **Compatible Commands:** /SCHEMA-CHECK, /PROMPT-ENGINEER
- **Conflicting Commands:** None
- **Output Requirements:** Schema-constrained prompt and Python validator
- **Validation Criteria:** Invalid JSON never silently accepted
- **Tool Requirements:** schema_validator, prompt_assembler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AI /STRUCT-OUTPUT Enforce strict 7-Gate status enum JSON schema on verification reports`

## /AI-RED-TEAM
- **Mode:** MODE-AI
- **Category:** AI Security Testing
- **Priority:** 91
- **Description:** Test AI prompts, RAG pipelines, and agent parsers against indirect prompt injection, system-prompt extraction, and tool abuse.
- **Required Inputs:** ai_system_spec
- **Optional Inputs:** tool_surface
- **Execution Workflow:**
  1. Craft benign-looking test cases containing injected instructions in data fields
  2. Test unicode homoglyphs, delimiter escapes, and role-confusion strings
  3. Verify guardrails reject or ignore injected directives
- **Compatible Commands:** /GUARDRAIL-SPEC, /ADVERSARIAL-TEST, /RED-TEAM-REVIEW
- **Conflicting Commands:** None
- **Output Requirements:** AI red-team test suite and resilience report
- **Validation Criteria:** Data-plane text never escalates into control-plane actions
- **Tool Requirements:** guardrail_tester, test_runner
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AI /AI-RED-TEAM Test GT-OMNI parser against injected commands hidden in task descriptions`

# MODE-GPU — Kaggle Dual-T4 & CUDA Specialist

## /DUAL-T4
- **Mode:** MODE-GPU
- **Category:** Kaggle Multi-GPU
- **Priority:** 95
- **Description:** Plan PyTorch/CUDA workloads across Kaggle's 2 x NVIDIA Tesla T4 (two separate ~16 GB VRAM devices, NOT a 32 GB contiguous pool).
- **Required Inputs:** workload_spec
- **Optional Inputs:** model_params_b, batch_size
- **Execution Workflow:**
  1. Enforce explicit two-device model: GPU:0 (16 GB) and GPU:1 (16 GB)
  2. Choose DDP (data parallel) when model fits <16 GB or pipeline/device_map split across GPUs
  3. Reserve safety headroom (~1.5-2 GB per GPU) for CUDA context and fragmentation
- **Compatible Commands:** /VRAM-BUDGET, /FP16-MIXED, /OOM-RECOVERY, /CUDA-PREFLIGHT
- **Conflicting Commands:** None
- **Output Requirements:** Dual-T4 placement plan and PyTorch config
- **Validation Criteria:** Explicitly never assumes 32 GB unified VRAM; GT-OMNI core remains GPU-optional
- **Tool Requirements:** vram_calculator, cuda_preflight
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/GT-OMNI /MODE-GPU /DUAL-T4 /VRAM-BUDGET Partition a 7B quantized inference workload across Kaggle 2xT4`

## /GPU-BENCHMARK
- **Mode:** MODE-GPU
- **Category:** GPU Performance
- **Priority:** 94
- **Description:** Design and run reproducible CUDA throughput, step-latency, and per-device peak VRAM benchmarks with warmup and cuda.synchronize().
- **Required Inputs:** benchmark_target
- **Optional Inputs:** device_ids
- **Execution Workflow:**
  1. Verify CUDA availability and print per-device names/VRAM
  2. Run warmup iterations before timing with torch.cuda.synchronize()
  3. Record tokens/samples per sec and max_memory_allocated per GPU
- **Compatible Commands:** /DUAL-T4, /CUDA-PREFLIGHT, /DATALOADER-OPT
- **Conflicting Commands:** None
- **Output Requirements:** Per-GPU benchmark script and metric table
- **Validation Criteria:** Uses cuda.synchronize(); separates GPU:0 and GPU:1 stats
- **Tool Requirements:** gpu_benchmarker, python_runtime
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /GPU-BENCHMARK Benchmark FP16 batch throughput on Kaggle T4 GPU:0 and GPU:1`

## /CUDA-PREFLIGHT
- **Mode:** MODE-GPU
- **Category:** Environment Check
- **Priority:** 92
- **Description:** Verify CUDA availability, PyTorch build compatibility, driver version, compute capability (T4 = SM 7.5), and NCCL readiness.
- **Required Inputs:** target_environment
- **Optional Inputs:** required_torch_features
- **Execution Workflow:**
  1. Check torch.cuda.is_available() and device_count() gracefully
  2. Verify SM 7.5 Turing capability (FP16 supported; no native BF16)
  3. Fail gracefully to CPU planning mode when no GPU is present
- **Compatible Commands:** /DUAL-T4, /FP16-MIXED
- **Conflicting Commands:** None
- **Output Requirements:** CUDA preflight check script and compatibility matrix
- **Validation Criteria:** Handles CPU-only hosts gracefully without crashing
- **Tool Requirements:** cuda_preflight, python_runtime
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /CUDA-PREFLIGHT Verify PyTorch CUDA and SM 7.5 compatibility before launching training`

## /FP16-MIXED
- **Mode:** MODE-GPU
- **Category:** Precision
- **Priority:** 88
- **Description:** Configure PyTorch AMP FP16 autocast and GradScaler properly for Turing Tesla T4 Tensor Cores while avoiding BF16 pitfalls.
- **Required Inputs:** model_training_loop
- **Optional Inputs:** loss_stability
- **Execution Workflow:**
  1. Use torch.amp.autocast('cuda', dtype=torch.float16) for T4
  2. Attach GradScaler to prevent FP16 gradient underflow
  3. Keep sensitive norms/losses in FP32
- **Compatible Commands:** /DUAL-T4, /VRAM-BUDGET
- **Conflicting Commands:** None
- **Output Requirements:** FP16 AMP + GradScaler configuration snippet
- **Validation Criteria:** Avoids unsupported native BF16 assumptions on T4
- **Tool Requirements:** vram_calculator
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /FP16-MIXED Configure safe FP16 mixed-precision training loop for Tesla T4`

## /QUANT-PROFILE
- **Mode:** MODE-GPU
- **Category:** Quantization
- **Priority:** 87
- **Description:** Evaluate compatible INT8/NF4 4-bit weight quantization tradeoffs to fit larger models inside 16 GB T4 VRAM budgets.
- **Required Inputs:** model_spec
- **Optional Inputs:** target_vram_gb, accuracy_tolerance
- **Execution Workflow:**
  1. Check library/kernel support for Turing SM 7.5 (e.g., bitsandbytes NF4/INT8)
  2. Estimate quantized weight + KV cache + overhead footprint
  3. Validate output quality degradation on eval slice
- **Compatible Commands:** /VRAM-BUDGET, /DUAL-T4, /EVAL-HARNESS
- **Conflicting Commands:** None
- **Output Requirements:** Quantization memory savings and compatibility profile
- **Validation Criteria:** SM 7.5 Turing kernel compatibility verified
- **Tool Requirements:** vram_calculator
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /QUANT-PROFILE Compare FP16 vs INT8 vs NF4 memory footprint on 16 GB T4`

## /VRAM-BUDGET
- **Mode:** MODE-GPU
- **Category:** Memory Accounting
- **Priority:** 91
- **Description:** Compute exact per-GPU VRAM breakdown across model weights, optimizer states, gradients, activations, KV cache, and CUDA overhead.
- **Required Inputs:** model_size, batch_and_seq_len
- **Optional Inputs:** precision, optimizer
- **Execution Workflow:**
  1. Calculate weights + optimizer + gradient bytes per device
  2. Estimate activation and KV-cache scaling with sequence length
  3. Enforce <= ~14.5 GB usable cap per 16 GB T4 device
- **Compatible Commands:** /DUAL-T4, /OOM-RECOVERY
- **Conflicting Commands:** None
- **Output Requirements:** Per-device 16 GB VRAM budget table
- **Validation Criteria:** Explicitly checks each T4 <= 16 GB independently
- **Tool Requirements:** vram_calculator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-GPU /VRAM-BUDGET Calculate per-GPU VRAM for batch=4, seq=2048 FP16 training on T4`

## /OOM-RECOVERY
- **Mode:** MODE-GPU
- **Category:** Stability
- **Priority:** 89
- **Description:** Implement out-of-memory resilience via gradient checkpointing, micro-batching, gradient accumulation, empty_cache, and fallback configs.
- **Required Inputs:** oom_workload
- **Optional Inputs:** target_effective_batch
- **Execution Workflow:**
  1. Enable activation/gradient checkpointing to trade compute for VRAM
  2. Lower micro-batch size while preserving effective batch via accumulation
  3. Add clean OOM catch-and-backoff handler without leaking tensors
- **Compatible Commands:** /VRAM-BUDGET, /CKPT-RESUME
- **Conflicting Commands:** None
- **Output Requirements:** OOM mitigation playbook and resilient training wrapper
- **Validation Criteria:** Deletes intermediate refs before torch.cuda.empty_cache()
- **Tool Requirements:** vram_calculator
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /OOM-RECOVERY Add automatic micro-batch backoff and gradient checkpointing on CUDA OOM`

## /DATA-PARALLEL
- **Mode:** MODE-GPU
- **Category:** Distributed Compute
- **Priority:** 84
- **Description:** Choose between PyTorch DDP (replicated model across 2 GPUs) and model/pipeline device_map sharding based on per-GPU VRAM fit.
- **Required Inputs:** model_footprint_gb
- **Optional Inputs:** dataset_throughput
- **Execution Workflow:**
  1. If single replica + activations fit <14.5 GB, prefer DDP across 2xT4
  2. If model exceeds 16 GB, shard layers sequentially via device_map
  3. Account for PCIe transfer overhead on Kaggle T4 hosts
- **Compatible Commands:** /DUAL-T4, /VRAM-BUDGET
- **Conflicting Commands:** None
- **Output Requirements:** DDP vs layer-sharding decision and launch config
- **Validation Criteria:** PCIe communication and 16 GB per-GPU caps accounted for
- **Tool Requirements:** vram_calculator
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /DATA-PARALLEL Decide between DDP and balanced device_map for 2xT4 training`

## /CKPT-RESUME
- **Mode:** MODE-GPU
- **Category:** Checkpointing
- **Priority:** 85
- **Description:** Implement atomic checkpoint saving and deterministic resume for Kaggle session time limits and preemptions.
- **Required Inputs:** training_state
- **Optional Inputs:** storage_quota_gb
- **Execution Workflow:**
  1. Save model, optimizer, scaler, RNG state, and step index atomically
  2. Keep rolling top-K checkpoints to respect Kaggle disk limits
  3. Verify resume reproduces exact loss trajectory
- **Compatible Commands:** /REPRODUCE-CHECK, /OOM-RECOVERY
- **Conflicting Commands:** None
- **Output Requirements:** Atomic checkpoint/resume helper spec
- **Validation Criteria:** Write-to-temp then atomic rename prevents corrupt checkpoints
- **Tool Requirements:** checkpoint_manager
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-GPU /CKPT-RESUME Design atomic checkpoint rotation for 9-hour Kaggle T4 sessions`

## /DATALOADER-OPT
- **Mode:** MODE-GPU
- **Category:** Input Pipeline
- **Priority:** 79
- **Description:** Eliminate GPU starvation by tuning PyTorch DataLoader workers, pin_memory, prefetch_factor, and non-blocking H2D transfers.
- **Required Inputs:** data_pipeline
- **Optional Inputs:** cpu_cores
- **Execution Workflow:**
  1. Benchmark data-loading time vs GPU step time
  2. Set num_workers to match Kaggle CPU cores safely without RAM OOM
  3. Use pin_memory=True and non_blocking=True transfers
- **Compatible Commands:** /GPU-BENCHMARK, /PERF-TUNE
- **Conflicting Commands:** None
- **Output Requirements:** Tuned DataLoader configuration and bottleneck check
- **Validation Criteria:** Host RAM limits checked alongside worker count
- **Tool Requirements:** gpu_benchmarker
- **Permission Requirements:** gpu_optional
- **Example Usage:** `/MODE-GPU /DATALOADER-OPT Tune DataLoader workers and pinned transfers to saturate Dual-T4`

# MODE-AUTOMATION — Workflow Automation Engineer

## /AUTO-WORKFLOW
- **Mode:** MODE-AUTOMATION
- **Category:** Automation Design
- **Priority:** 90
- **Description:** Design end-to-end automated workflows with deterministic inputs, idempotency keys, error boundaries, and audit logging.
- **Required Inputs:** workflow_goal
- **Optional Inputs:** triggers, targets
- **Execution Workflow:**
  1. Define trigger, inputs, and explicit side-effect boundaries
  2. Assign idempotency keys to all external mutations
  3. Emit structured execution summaries per run
- **Compatible Commands:** /DRY-RUN-SIM, /STATE-MACHINE, /RETRY-BACKOFF
- **Conflicting Commands:** None
- **Output Requirements:** Idempotent automation architecture and script spec
- **Validation Criteria:** Re-running same input produces no duplicate side effects
- **Tool Requirements:** execution_planner, state_machine_builder
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-AUTOMATION /AUTO-WORKFLOW Automate daily verification report export with idempotent filenames`

## /CRON-DESIGN
- **Mode:** MODE-AUTOMATION
- **Category:** Scheduling
- **Priority:** 84
- **Description:** Design resilient recurring schedules with jitter, overlap-locking, timezone clarity, missed-run policies, and failure alerts.
- **Required Inputs:** schedule_cadence
- **Optional Inputs:** job_duration, timezone
- **Execution Workflow:**
  1. Specify explicit timezone/UTC cron expression and jitter
  2. Prevent overlapping runs with lockfiles or leases
  3. Define catch-up vs skip policy after downtime
- **Compatible Commands:** /AUTO-WORKFLOW, /NOTIFY-ROUTER
- **Conflicting Commands:** None
- **Output Requirements:** Resilient cron/scheduler specification
- **Validation Criteria:** Overlap lock and failure alerting included
- **Tool Requirements:** scheduler_spec
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AUTOMATION /CRON-DESIGN Design daily 08:00 IST digest job with overlap protection and jitter`

## /WEBHOOK-BRIDGE
- **Mode:** MODE-AUTOMATION
- **Category:** Event Integration
- **Priority:** 82
- **Description:** Build secure webhook receivers verifying HMAC signatures, replay timestamps, fast 2xx queueing, and idempotent processing.
- **Required Inputs:** webhook_source
- **Optional Inputs:** downstream_action
- **Execution Workflow:**
  1. Verify constant-time HMAC signature and timestamp window before parsing
  2. Acknowledge fast and offload work to durable queue
  3. Deduplicate delivery IDs
- **Compatible Commands:** /EVENT-FLOW, /INPUT-HARDEN
- **Conflicting Commands:** None
- **Output Requirements:** Hardened webhook ingestion and deduplication spec
- **Validation Criteria:** HMAC verification and replay window enforced
- **Tool Requirements:** code_search
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AUTOMATION /WEBHOOK-BRIDGE Design HMAC-verified webhook handler for GitHub release events`

## /ETL-PIPELINE
- **Mode:** MODE-AUTOMATION
- **Category:** Data Pipelines
- **Priority:** 83
- **Description:** Design extract-transform-load pipelines with incremental watermarks, schema validation, quarantine tables, and atomic swaps.
- **Required Inputs:** source_and_sink
- **Optional Inputs:** schema_contract
- **Execution Workflow:**
  1. Track high-watermark incremental checkpoints
  2. Route malformed rows to quarantine instead of crashing batch
  3. Commit target partitions atomically
- **Compatible Commands:** /DATA-SANITY, /SCHEMA-CHECK
- **Conflicting Commands:** None
- **Output Requirements:** Fault-tolerant ETL pipeline specification
- **Validation Criteria:** Bad records quarantined with diagnostic reasons
- **Tool Requirements:** schema_validator, state_machine_builder
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUTOMATION /ETL-PIPELINE Design incremental JSONL-to-SQLite ingestion pipeline with quarantine`

## /RETRY-BACKOFF
- **Mode:** MODE-AUTOMATION
- **Category:** Fault Tolerance
- **Priority:** 86
- **Description:** Implement exponential backoff with full jitter, error classification (retryable vs permanent), and circuit-breaker thresholds.
- **Required Inputs:** external_dependency
- **Optional Inputs:** timeout_budget
- **Execution Workflow:**
  1. Classify HTTP 429/5xx vs 4xx permanent failures
  2. Cap total retry attempts and elapsed deadline
  3. Open circuit breaker on sustained outage to avoid retry storms
- **Compatible Commands:** /SYSTEMS-DYNAMICS, /RATE-LIMITER
- **Conflicting Commands:** None
- **Output Requirements:** Retry, jitter, and circuit-breaker policy
- **Validation Criteria:** Non-retryable 4xx errors fail fast; total budget capped
- **Tool Requirements:** retry_policy
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AUTOMATION /RETRY-BACKOFF Configure bounded exponential backoff with jitter for external API client`

## /STATE-MACHINE
- **Mode:** MODE-AUTOMATION
- **Category:** State Persistence
- **Priority:** 85
- **Description:** Model multi-step workflows as explicit finite-state machines persisted to disk/DB so interrupted runs resume cleanly.
- **Required Inputs:** workflow_steps
- **Optional Inputs:** persistence_store
- **Execution Workflow:**
  1. Enumerate valid states and allowed transitions
  2. Persist state transitions atomically after each step
  3. Reject illegal transitions and support safe resume
- **Compatible Commands:** /AGENT-WORKFLOW, /CKPT-RESUME
- **Conflicting Commands:** None
- **Output Requirements:** State transition table and persistence spec
- **Validation Criteria:** Illegal transitions rejected cleanly
- **Tool Requirements:** state_machine_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AUTOMATION /STATE-MACHINE Model 7-Gate verification lifecycle as a resumable state machine`

## /RATE-LIMITER
- **Mode:** MODE-AUTOMATION
- **Category:** Throttling
- **Priority:** 79
- **Description:** Enforce token-bucket or sliding-window client/server rate limits to respect downstream quotas and prevent abuse.
- **Required Inputs:** quota_limits
- **Optional Inputs:** burst_profile
- **Execution Workflow:**
  1. Select token-bucket or sliding-window algorithm matching burst rules
  2. Respect Retry-After headers cleanly
  3. Isolate rate buckets per tenant or key
- **Compatible Commands:** /RETRY-BACKOFF, /SCALE-DESIGN
- **Conflicting Commands:** None
- **Output Requirements:** Rate-limiter configuration and quota guard
- **Validation Criteria:** Burst and sustained caps enforced accurately
- **Tool Requirements:** retry_policy
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AUTOMATION /RATE-LIMITER Design client-side token-bucket limiter for search API quota`

## /NOTIFY-ROUTER
- **Mode:** MODE-AUTOMATION
- **Category:** Alert Routing
- **Priority:** 76
- **Description:** Route automation and verification outcomes by severity with deduplication, quiet hours, and actionable context links.
- **Required Inputs:** event_severities
- **Optional Inputs:** channels
- **Execution Workflow:**
  1. Classify events into Critical, Actionable, and Digest tiers
  2. Deduplicate repeated alerts within cooldown window
  3. Include exact artifact link and next action in payload
- **Compatible Commands:** /CRON-DESIGN, /OBSERVE-STACK
- **Conflicting Commands:** None
- **Output Requirements:** Severity-based notification routing matrix
- **Validation Criteria:** Low-severity chatter batched into digests
- **Tool Requirements:** execution_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-AUTOMATION /NOTIFY-ROUTER Route Gate FAIL alerts immediately while batching PASS summaries`

## /DRY-RUN-SIM
- **Mode:** MODE-AUTOMATION
- **Category:** Safe Simulation
- **Priority:** 88
- **Description:** Simulate automation scripts in read-only dry-run mode, printing every planned write, delete, or API call before execution.
- **Required Inputs:** automation_plan
- **Optional Inputs:** target_workspace
- **Execution Workflow:**
  1. Intercept or guard all mutating operations behind `--dry-run`
  2. Emit exact diff/target paths and operation counts
  3. Require explicit `--apply` or confirmation for destructive ops
- **Compatible Commands:** /EXEC-PLAN, /CONTAIN-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Dry-run simulation transcript with zero mutations
- **Validation Criteria:** Target filesystem/state verified unchanged after dry run
- **Tool Requirements:** dry_run_simulator
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUTOMATION /DRY-RUN-SIM Simulate cleanup of stale scratch reports before applying`

## /CLI-SCRIPT
- **Mode:** MODE-AUTOMATION
- **Category:** Scripting
- **Priority:** 81
- **Description:** Generate portable cross-platform automation scripts (Python/PowerShell) with strict error handling, exit codes, and `--dry-run`.
- **Required Inputs:** automation_task
- **Optional Inputs:** target_os
- **Execution Workflow:**
  1. Use standard library Python where cross-platform parity matters
  2. Avoid brittle shell string interpolation
  3. Return meaningful exit codes and structured logs
- **Compatible Commands:** /CLI-BUILD, /DRY-RUN-SIM
- **Conflicting Commands:** None
- **Output Requirements:** Cross-platform runnable script with usage examples
- **Validation Criteria:** Zero unquoted path issues or OS-specific assumptions
- **Tool Requirements:** filesystem_rw, python_runtime
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-AUTOMATION /CLI-SCRIPT Write cross-platform Python runner exporting all GT-OMNI docs/reports`

# MODE-STRATEGY — Technical & Product Strategist

## /ROADMAP-PHASE
- **Mode:** MODE-STRATEGY
- **Category:** Roadmapping
- **Priority:** 90
- **Description:** Sequence multi-phase project delivery by hard dependencies, risk reduction, and verifiable phase-exit gates.
- **Required Inputs:** project_goals
- **Optional Inputs:** constraints, timeline
- **Execution Workflow:**
  1. Group work into cohesive sequential phases
  2. Front-load high-uncertainty architectural and env checks
  3. Attach concrete exit criteria to every phase
- **Compatible Commands:** /EXEC-PLAN, /RISK-REGISTER
- **Conflicting Commands:** None
- **Output Requirements:** Phased roadmap table with dependencies and exit gates
- **Validation Criteria:** Every phase has objective completion criteria
- **Tool Requirements:** roadmap_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /ROADMAP-PHASE Plan Phase 0-9 rollout for GT-OMNI v1.0`

## /RISK-REGISTER
- **Mode:** MODE-STRATEGY
- **Category:** Risk Management
- **Priority:** 88
- **Description:** Identify technical, security, schedule, and operational risks with likelihood, impact, early triggers, and mitigations.
- **Required Inputs:** project_scope
- **Optional Inputs:** dependencies
- **Execution Workflow:**
  1. Brainstorm failure modes across tech, people, dependencies, and security
  2. Score likelihood x impact and assign clear owner
  3. Define concrete trigger and pre-built mitigation
- **Compatible Commands:** /ASSUMPTION-AUDIT, /CONTINGENCY-PLAN
- **Conflicting Commands:** None
- **Output Requirements:** Prioritized risk register table
- **Validation Criteria:** Top risks have concrete triggers and owners
- **Tool Requirements:** risk_matrix
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /RISK-REGISTER Build risk register for offline-first AI framework deployment`

## /BUILD-VS-BUY
- **Mode:** MODE-STRATEGY
- **Category:** Strategic Sourcing
- **Priority:** 83
- **Description:** Evaluate custom build vs open-source adoption vs SaaS purchase across TCO, lock-in, privacy, and maintenance burden.
- **Required Inputs:** capability_need
- **Optional Inputs:** candidates, constraints
- **Execution Workflow:**
  1. Compare 3-year engineering/maintenance cost vs licensing/lock-in
  2. Factor data-residency, offline needs, and exit cost
  3. Recommend clear option with revisit triggers
- **Compatible Commands:** /TRADEOFF-MATRIX, /DEP-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Build-vs-Buy comparison matrix and recommendation
- **Validation Criteria:** Hidden maintenance and exit costs accounted for
- **Tool Requirements:** decision_modeler
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /BUILD-VS-BUY Evaluate custom stdlib YAML subset loader vs requiring PyYAML dependency`

## /KPI-FRAMEWORK
- **Mode:** MODE-STRATEGY
- **Category:** Metrics
- **Priority:** 79
- **Description:** Design balanced leading and lagging KPIs with guardrail metrics preventing Goodhart's Law gaming.
- **Required Inputs:** strategic_objective
- **Optional Inputs:** observable_signals
- **Execution Workflow:**
  1. Pair output speed/volume KPIs with quality/defect guardrails
  2. Ensure every metric has a verifiable data source
  3. Define baseline and target review cadence
- **Compatible Commands:** /SLO-BUDGET, /EVAL-HARNESS
- **Conflicting Commands:** None
- **Output Requirements:** KPI tree with leading, lagging, and guardrail metrics
- **Validation Criteria:** Every metric paired with anti-gaming guardrail
- **Tool Requirements:** slo_calculator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /KPI-FRAMEWORK Define engineering quality and velocity KPIs for GT-OMNI releases`

## /PRIORITY-RICE
- **Mode:** MODE-STRATEGY
- **Category:** Prioritization
- **Priority:** 77
- **Description:** Score and rank backlog items transparently using Reach, Impact, Confidence, Effort, and risk-reduction adjustments.
- **Required Inputs:** candidate_items
- **Optional Inputs:** capacity
- **Execution Workflow:**
  1. Normalize scoring scales across items
  2. Penalize low-confidence estimates explicitly
  3. Surface quick high-ROI wins vs strategic foundation work
- **Compatible Commands:** /ROADMAP-PHASE, /SCOPE-LOCK
- **Conflicting Commands:** None
- **Output Requirements:** Ranked RICE prioritization table
- **Validation Criteria:** Confidence scores reflected honestly
- **Tool Requirements:** rice_scorer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /PRIORITY-RICE Rank post-v1.0 GT-OMNI enhancements (dashboard, SQLite store, plugins)`

## /STAKEHOLDER-MAP
- **Mode:** MODE-STRATEGY
- **Category:** Alignment
- **Priority:** 74
- **Description:** Map stakeholder roles, decision authority (RACI), information needs, and escalation paths for complex initiatives.
- **Required Inputs:** initiative_scope
- **Optional Inputs:** stakeholders
- **Execution Workflow:**
  1. Assign clear Responsible/Accountable/Consulted/Informed roles
  2. Avoid dual-ownership ambiguity on critical sign-offs
  3. Set communication cadence matching risk level
- **Compatible Commands:** /HANDOFF-PACK, /EXEC-SUMMARY
- **Conflicting Commands:** None
- **Output Requirements:** RACI matrix and communication plan
- **Validation Criteria:** Single Accountable owner per deliverable
- **Tool Requirements:** roadmap_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /STAKEHOLDER-MAP Define RACI across security, engineering, and QA release gates`

## /RESOURCE-PLAN
- **Mode:** MODE-STRATEGY
- **Category:** Capacity Planning
- **Priority:** 78
- **Description:** Allocate compute, budget, tooling, and engineering effort realistically across project phases with explicit buffer.
- **Required Inputs:** roadmap_phases
- **Optional Inputs:** available_budget_or_compute
- **Execution Workflow:**
  1. Estimate compute, storage, and effort per phase
  2. Flag external quotas (e.g., Kaggle GPU hours) early
  3. Include verification/rework buffer (15-25%)
- **Compatible Commands:** /ROADMAP-PHASE, /CLOUD-COST
- **Conflicting Commands:** None
- **Output Requirements:** Phase-by-phase resource and compute allocation plan
- **Validation Criteria:** Verification/rework capacity explicitly budgeted
- **Tool Requirements:** roadmap_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /RESOURCE-PLAN Plan CPU dev vs Kaggle Dual-T4 benchmark quota allocation`

## /CONTINGENCY-PLAN
- **Mode:** MODE-STRATEGY
- **Category:** Fallback Strategy
- **Priority:** 82
- **Description:** Prepare pre-agreed fallback paths for critical blockers (missing network, API outage, hardware failure, or schedule slip).
- **Required Inputs:** critical_path_risks
- **Optional Inputs:** minimum_viable_outcome
- **Execution Workflow:**
  1. Define explicit trigger threshold activating each contingency
  2. Prepare degraded/offline fallback preserving core value
  3. Verify fallback prerequisites ahead of crisis
- **Compatible Commands:** /RISK-REGISTER, /DR-BLUEPRINT
- **Conflicting Commands:** None
- **Output Requirements:** Trigger-to-fallback contingency matrix
- **Validation Criteria:** Offline/degraded fallback tested or ready
- **Tool Requirements:** risk_matrix
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /CONTINGENCY-PLAN Define fallback plan when PyPI/network or GPU hardware is unavailable`

## /EXEC-SUMMARY
- **Mode:** MODE-STRATEGY
- **Category:** Executive Communication
- **Priority:** 85
- **Description:** Distill complex technical audits or proposals into a crisp executive memo highlighting options, cost/risk, and a clear recommendation.
- **Required Inputs:** detailed_findings
- **Optional Inputs:** decision_needed
- **Execution Workflow:**
  1. Lead with recommendation and decision impact
  2. Summarize 2-3 options with concrete tradeoffs
  3. State unresolved risks and exact next approval needed
- **Compatible Commands:** /QUICK-BRIEF, /INTEL-BRIEF
- **Conflicting Commands:** /MAX-DEPTH
- **Output Requirements:** 1-page structured executive decision memo
- **Validation Criteria:** Clear decision ask and honest risk disclosure
- **Tool Requirements:** report_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /EXEC-SUMMARY Summarize GT-OMNI v1.0 readiness, test results, and next steps`

## /POST-LAUNCH-PLAN
- **Mode:** MODE-STRATEGY
- **Category:** Day-2 Operations
- **Priority:** 76
- **Description:** Plan post-release monitoring, user feedback triage, patch cadence, and deprecation/maintenance governance.
- **Required Inputs:** released_system
- **Optional Inputs:** support_tier
- **Execution Workflow:**
  1. Define Day-1/Week-1 health checks and telemetry review
  2. Establish issue triage SLA and security patch process
  3. Schedule periodic registry/doc hygiene audits
- **Compatible Commands:** /SLO-BUDGET, /RUNBOOK-GEN
- **Conflicting Commands:** None
- **Output Requirements:** Day-2 operational support and maintenance plan
- **Validation Criteria:** Security patch and feedback loops defined
- **Tool Requirements:** roadmap_planner
- **Permission Requirements:** none
- **Example Usage:** `/MODE-STRATEGY /POST-LAUNCH-PLAN Define maintenance and registry-extension workflow for GT-OMNI v1.x`

# MODE-CREATOR — Technical Documentation & Content Architect

## /DOC-BLUEPRINT
- **Mode:** MODE-CREATOR
- **Category:** Documentation Architecture
- **Priority:** 90
- **Description:** Architect a cohesive documentation suite separating quickstart, architecture, reference handbooks, security, and troubleshooting.
- **Required Inputs:** project_scope
- **Optional Inputs:** target_audiences
- **Execution Workflow:**
  1. Map user, operator, contributor, and security-reviewer journeys
  2. Eliminate duplication across docs via cross-links
  3. Verify every documented command against actual CLI
- **Compatible Commands:** /USER-MANUAL, /HALLUCINATION-GUARD
- **Conflicting Commands:** None
- **Output Requirements:** Structured multi-file documentation set
- **Validation Criteria:** Zero stale paths or undocumented core features
- **Tool Requirements:** markdown_writer, doc_verifier
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-CREATOR /DOC-BLUEPRINT Create full docs/ suite for GT-OMNI v1.0`

## /TUTORIAL-BUILD
- **Mode:** MODE-CREATOR
- **Category:** Tutorials
- **Priority:** 84
- **Description:** Write reproducible step-by-step tutorials where every command, flag, and expected output snippet is directly verified.
- **Required Inputs:** feature_workflow
- **Optional Inputs:** learner_prerequisites
- **Execution Workflow:**
  1. State prerequisites and exact directory setup
  2. Present runnable commands with realistic verified output
  3. Include common error checks at key steps
- **Compatible Commands:** /USER-MANUAL, /CLI-BUILD
- **Conflicting Commands:** None
- **Output Requirements:** Verified step-by-step Markdown tutorial
- **Validation Criteria:** All tutorial commands tested in target environment
- **Tool Requirements:** markdown_writer, python_runtime
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-CREATOR /TUTORIAL-BUILD Write walkthrough showing how to stack commands and export a report`

## /DIAGRAM-SPEC
- **Mode:** MODE-CREATOR
- **Category:** Visual Architecture
- **Priority:** 85
- **Description:** Generate valid Mermaid flowcharts, sequence diagrams, state machines, and ER diagrams with clean escaped labels.
- **Required Inputs:** system_flow
- **Optional Inputs:** diagram_type
- **Execution Workflow:**
  1. Choose supported Mermaid diagram type (flowchart, sequence, state, class, er)
  2. Quote labels containing parentheses/brackets
  3. Avoid unsupported syntax or HTML tags in labels
- **Compatible Commands:** /ARCHITECT-PRO, /EVENT-FLOW
- **Conflicting Commands:** None
- **Output Requirements:** Valid Mermaid diagram block with brief legend
- **Validation Criteria:** Syntax adheres strictly to standard Mermaid parser rules
- **Tool Requirements:** diagram_generator
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CREATOR /DIAGRAM-SPEC Generate Mermaid flowchart for GT-OMNI orchestration & 7-Gate verification`

## /PITCH-DECK
- **Mode:** MODE-CREATOR
- **Category:** Technical Narrative
- **Priority:** 75
- **Description:** Structure a concise technical or product slide narrative covering problem, architecture, proof, security, and roadmap.
- **Required Inputs:** project_value
- **Optional Inputs:** audience
- **Execution Workflow:**
  1. Open with concrete problem and verifiable capability gap
  2. Present architecture and real verified benchmarks/tests
  3. Close with adoption path and roadmap
- **Compatible Commands:** /EXEC-SUMMARY, /CASE-STUDY
- **Conflicting Commands:** None
- **Output Requirements:** Slide-by-slide narrative outline with speaker notes
- **Validation Criteria:** Metrics and proof slides cite only verified facts
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CREATOR /PITCH-DECK Outline 8-slide technical overview of GT-OMNI v1.0`

## /CHANGELOG-GEN
- **Mode:** MODE-CREATOR
- **Category:** Release Notes
- **Priority:** 78
- **Description:** Generate structured release notes organized into Added, Changed, Fixed, Security, and Breaking Changes from verified diffs.
- **Required Inputs:** version_tag, verified_changes
- **Optional Inputs:** previous_tag
- **Execution Workflow:**
  1. Group verified changes by user-impact category
  2. Highlight breaking changes and migration steps first
  3. Avoid listing unmerged or unverified work
- **Compatible Commands:** /DIFF-VERIFY, /QA-SIGNOFF
- **Conflicting Commands:** None
- **Output Requirements:** Keep-a-Changelog formatted release notes
- **Validation Criteria:** Matches verified commit/file state
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CREATOR /CHANGELOG-GEN Generate v1.0.0 release notes for GT-OMNI initial build`

## /USER-MANUAL
- **Mode:** MODE-CREATOR
- **Category:** User Guides
- **Priority:** 88
- **Description:** Author a practical end-user handbook covering installation, everyday workflows, flags, exports, and recovery from common errors.
- **Required Inputs:** application_cli
- **Optional Inputs:** target_users
- **Execution Workflow:**
  1. Document zero-dependency setup and exact CLI syntax
  2. Provide 6+ concrete copy-pasteable workflow examples
  3. Link directly to troubleshooting for common mistakes
- **Compatible Commands:** /DOC-BLUEPRINT, /CLI-BUILD
- **Conflicting Commands:** None
- **Output Requirements:** Comprehensive user_guide.md
- **Validation Criteria:** Every documented flag verified against CLI parser
- **Tool Requirements:** markdown_writer, doc_verifier
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-CREATOR /USER-MANUAL Write docs/user_guide.md for GT-OMNI CLI`

## /STYLE-ADAPT
- **Mode:** MODE-CREATOR
- **Category:** Tone & Format
- **Priority:** 74
- **Description:** Adapt existing technical prose for executive, developer, or beginner audiences without distorting factual or technical accuracy.
- **Required Inputs:** source_text, target_audience
- **Optional Inputs:** output_format
- **Execution Workflow:**
  1. Adjust abstraction level and structure to audience
  2. Preserve all numbers, caveats, and safety boundaries verbatim
  3. Remove jargon when writing for non-specialists
- **Compatible Commands:** /MULTI-LANG, /EXEC-SUMMARY
- **Conflicting Commands:** None
- **Output Requirements:** Audience-adapted document
- **Validation Criteria:** Zero factual distortion across tone shift
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CREATOR /STYLE-ADAPT Adapt architecture.md security section for non-security product managers`

## /VISUAL-BRIEF
- **Mode:** MODE-CREATOR
- **Category:** UI/UX Specification
- **Priority:** 73
- **Description:** Write an actionable UI/dashboard layout, data-binding, and interaction spec ready for future frontend implementation.
- **Required Inputs:** ui_goals
- **Optional Inputs:** data_contracts
- **Execution Workflow:**
  1. Define view hierarchy, states (loading/empty/error), and accessibility
  2. Map UI widgets directly to verified backend JSON schemas
  3. Separate spec clearly from actually implemented UI
- **Compatible Commands:** /API-CONTRACT, /ARCHITECT-PRO
- **Conflicting Commands:** None
- **Output Requirements:** Frontend UI wireframe & data-binding spec
- **Validation Criteria:** Explicitly marked as design spec unless UI code exists
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CREATOR /VISUAL-BRIEF Draft future optional GT-OMNI browser dashboard UI spec`

## /FAQ-CURATE
- **Mode:** MODE-CREATOR
- **Category:** Q&A Support
- **Priority:** 76
- **Description:** Curate high-value FAQs addressing real user edge cases, limitations, offline behavior, and GPU misconceptions.
- **Required Inputs:** system_docs
- **Optional Inputs:** common_questions
- **Execution Workflow:**
  1. Collect recurring pitfalls and boundary misconceptions
  2. Provide direct, crisp answers with exact commands/links
  3. State unsupported scenarios plainly
- **Compatible Commands:** /RUNBOOK-GEN, /USER-MANUAL
- **Conflicting Commands:** None
- **Output Requirements:** Verified FAQ section
- **Validation Criteria:** Answers grounded in verified system behavior
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-CREATOR /FAQ-CURATE Curate FAQ explaining Dual-T4 16GB vs 32GB and CPU-only core usage`

## /CASE-STUDY
- **Mode:** MODE-CREATOR
- **Category:** Empirical Narrative
- **Priority:** 75
- **Description:** Document a technical problem, implemented solution, and verified before/after metrics in a concise case-study format.
- **Required Inputs:** project_outcome
- **Optional Inputs:** verified_metrics
- **Execution Workflow:**
  1. Describe baseline pain point and constraints
  2. Detail architectural/engineering changes made
  3. Report only directly measured before/after improvements
- **Compatible Commands:** /FACT-GATE, /DIFF-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** Evidence-backed technical case study
- **Validation Criteria:** All numbers strictly measured and cited
- **Tool Requirements:** markdown_writer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-CREATOR /CASE-STUDY Document how deterministic conflict resolution stabilized multi-mode command stacks`

# MODE-TRAINER — Technical Educator & Safe Lab Designer

## /CURRICULUM-DESIGN
- **Mode:** MODE-TRAINER
- **Category:** Learning Paths
- **Priority:** 84
- **Description:** Design progressive, competency-based technical curricula moving from foundational mental models to verified hands-on mastery.
- **Required Inputs:** subject_domain
- **Optional Inputs:** learner_level, duration
- **Execution Workflow:**
  1. Define prerequisite skills and terminal competencies
  2. Sequence modules with increasing complexity
  3. Pair every module with practical verification exercises
- **Compatible Commands:** /SAFE-LAB, /QUIZ-BENCH
- **Conflicting Commands:** None
- **Output Requirements:** Structured multi-module curriculum
- **Validation Criteria:** Clear prerequisites and measurable mastery checks
- **Tool Requirements:** curriculum_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-TRAINER /CURRICULUM-DESIGN Build 4-week defensive Python & AppSec mastery curriculum`

## /SAFE-LAB
- **Mode:** MODE-TRAINER
- **Category:** Defensive Labs
- **Priority:** 88
- **Description:** Design isolated, local-only defensive cybersecurity or systems-engineering labs with explicit ethical guardrails and reset scripts.
- **Required Inputs:** learning_objective
- **Optional Inputs:** sandbox_constraints
- **Execution Workflow:**
  1. Contain all targets strictly inside local isolated directories/containers
  2. Focus on detection, hardening, or log forensics rather than offensive abuse
  3. Include automated verification and clean teardown
- **Compatible Commands:** /CURRICULUM-DESIGN, /HARDEN-BASELINE
- **Conflicting Commands:** None
- **Output Requirements:** Isolated local lab guide and verification script
- **Validation Criteria:** Strictly defensive and self-contained offline
- **Tool Requirements:** sandbox_lab_spec, filesystem_rw
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-TRAINER /SAFE-LAB Create safe local log-triage lab for spotting path-traversal attempts`

## /SOCRATIC-GUIDE
- **Mode:** MODE-TRAINER
- **Category:** Guided Coaching
- **Priority:** 78
- **Description:** Coach the user toward solving a debugging or design challenge through targeted questions and progressive hints rather than immediate spoilers.
- **Required Inputs:** learner_problem
- **Optional Inputs:** current_attempt
- **Execution Workflow:**
  1. Identify exact conceptual misconception in user's attempt
  2. Ask 1-2 diagnostic questions pointing at the root mechanism
  3. Provide minimal hint tier before revealing full solution on request
- **Compatible Commands:** /MENTAL-MODEL, /ROOT-CAUSE
- **Conflicting Commands:** None
- **Output Requirements:** Progressive Socratic hint response
- **Validation Criteria:** Respects user's pacing while remaining technically accurate
- **Tool Requirements:** curriculum_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-TRAINER /SOCRATIC-GUIDE Guide learner through debugging a Python mutable-default-argument bug`

## /QUIZ-BENCH
- **Mode:** MODE-TRAINER
- **Category:** Assessment
- **Priority:** 79
- **Description:** Create conceptual and scenario-based diagnostic questions with detailed answer keys explaining why distractors fail.
- **Required Inputs:** topic_scope
- **Optional Inputs:** difficulty, question_count
- **Execution Workflow:**
  1. Write scenario-grounded questions testing understanding over rote recall
  2. Include plausible distractors exposing common pitfalls
  3. Provide clear rubric and explanation per option
- **Compatible Commands:** /CURRICULUM-DESIGN, /SKILL-DIAGNOSE
- **Conflicting Commands:** None
- **Output Requirements:** Diagnostic assessment with rubric and answer key
- **Validation Criteria:** Every distractor explanation is technically accurate
- **Tool Requirements:** rubric_designer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-TRAINER /QUIZ-BENCH Create 10 scenario questions on Dual-T4 VRAM math and AMP FP16`

## /CODE-KATA
- **Mode:** MODE-TRAINER
- **Category:** Coding Practice
- **Priority:** 82
- **Description:** Generate focused engineering katas with starter interfaces, edge-case constraints, and automated unittest verification.
- **Required Inputs:** target_skill
- **Optional Inputs:** language
- **Execution Workflow:**
  1. Define compact real-world problem and function contract
  2. Provide clean starter skeleton and hidden/visible test cases
  3. Verify solution tests pass locally
- **Compatible Commands:** /UNIT-TEST-GEN, /MENTOR-REVIEW
- **Conflicting Commands:** None
- **Output Requirements:** Starter code kata and automated unittest harness
- **Validation Criteria:** Tests run cleanly out of the box
- **Tool Requirements:** kata_generator, test_runner
- **Permission Requirements:** workspace_write
- **Example Usage:** `/MODE-TRAINER /CODE-KATA Build Python kata on deterministic topological sorting with cycle detection`

## /MENTOR-REVIEW
- **Mode:** MODE-TRAINER
- **Category:** Constructive Review
- **Priority:** 80
- **Description:** Provide supportive, senior-engineer code/architecture feedback prioritizing correctness, clarity, edge cases, and next learning steps.
- **Required Inputs:** learner_submission
- **Optional Inputs:** focus_areas
- **Execution Workflow:**
  1. Acknowledge sound design choices explicitly
  2. Highlight top 2-3 high-leverage improvements with concrete examples
  3. Avoid nitpicking style when structural bugs exist
- **Compatible Commands:** /REFACTOR-CLEAN, /CODE-KATA
- **Conflicting Commands:** None
- **Output Requirements:** Structured constructive code review
- **Validation Criteria:** Actionable examples accompany every critique
- **Tool Requirements:** code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-TRAINER /MENTOR-REVIEW Review student's CLI parser implementation for edge-case handling`

## /MENTAL-MODEL
- **Mode:** MODE-TRAINER
- **Category:** Conceptual Clarity
- **Priority:** 77
- **Description:** Explain intricate technical mechanisms using accurate, boundary-checked mental models and concrete execution traces.
- **Required Inputs:** complex_concept
- **Optional Inputs:** audience_background
- **Execution Workflow:**
  1. Connect mechanism to familiar foundational invariant
  2. Walk through concrete step-by-step trace
  3. Explicitly state where the mental model breaks down
- **Compatible Commands:** /ANALOGY-STRESS, /FIRST-PRINCIPLES
- **Conflicting Commands:** None
- **Output Requirements:** Mental model explanation with concrete trace and limits
- **Validation Criteria:** Model limits explicitly disclosed
- **Tool Requirements:** curriculum_builder
- **Permission Requirements:** none
- **Example Usage:** `/MODE-TRAINER /MENTAL-MODEL Explain Python dataclass immutability vs shallow container mutation`

## /CHEATSHEET-GEN
- **Mode:** MODE-TRAINER
- **Category:** Quick Reference
- **Priority:** 81
- **Description:** Produce a dense, verified quick-reference sheet of commands, flags, patterns, and common gotchas.
- **Required Inputs:** tool_or_framework
- **Optional Inputs:** scope
- **Execution Workflow:**
  1. Group items by task workflow rather than random alphabetical order
  2. Verify every flag/syntax against real code or docs
  3. Include top 'watch out for' gotchas
- **Compatible Commands:** /USER-MANUAL, /HALLUCINATION-GUARD
- **Conflicting Commands:** None
- **Output Requirements:** Compact verified Markdown cheatsheet
- **Validation Criteria:** Zero unverified flags or broken syntax
- **Tool Requirements:** markdown_writer, doc_verifier
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-TRAINER /CHEATSHEET-GEN Generate 1-page GT-OMNI CLI & command-stacking cheatsheet`

## /CAPSTONE-SPEC
- **Mode:** MODE-TRAINER
- **Category:** Project Design
- **Priority:** 76
- **Description:** Author an end-to-end capstone project specification with realistic constraints, milestones, security requirements, and grading rubric.
- **Required Inputs:** domain_stack
- **Optional Inputs:** target_hours
- **Execution Workflow:**
  1. Define realistic functional + security + testing deliverables
  2. Provide milestone checkpoints and acceptance rubric
  3. Exclude impossible or paywalled resource dependencies
- **Compatible Commands:** /CURRICULUM-DESIGN, /ACCEPTANCE-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Capstone brief and weighted grading rubric
- **Validation Criteria:** Achievable using free local open-source tools
- **Tool Requirements:** rubric_designer
- **Permission Requirements:** none
- **Example Usage:** `/MODE-TRAINER /CAPSTONE-SPEC Design capstone project building a verifiable offline task orchestrator`

## /SKILL-DIAGNOSE
- **Mode:** MODE-TRAINER
- **Category:** Skill Assessment
- **Priority:** 75
- **Description:** Diagnose gaps in prerequisite knowledge from a user's questions or code and prescribe targeted practice modules.
- **Required Inputs:** user_work_or_goals
- **Optional Inputs:** target_role
- **Execution Workflow:**
  1. Map demonstrated strengths vs recurring error patterns
  2. Identify missing foundational prerequisites
  3. Recommend ordered targeted exercises
- **Compatible Commands:** /CURRICULUM-DESIGN, /QUIZ-BENCH
- **Conflicting Commands:** None
- **Output Requirements:** Skill-gap diagnostic and tailored study sequence
- **Validation Criteria:** Recommendations proportional to actual observed gaps
- **Tool Requirements:** curriculum_builder
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-TRAINER /SKILL-DIAGNOSE Diagnose async/testing skill gaps from sample Python project`

# MODE-AUDITOR — Governance, Compliance & Release Auditor

## /COMPLIANCE-GAP
- **Mode:** MODE-AUDITOR
- **Category:** Compliance
- **Priority:** 92
- **Description:** Assess controls, documentation, and technical configurations against stated standards or internal policies to map actionable gaps.
- **Required Inputs:** control_framework, system_evidence
- **Optional Inputs:** scope
- **Execution Workflow:**
  1. Enumerate control requirements cleanly
  2. Map each control to observed code, config, or process evidence
  3. Mark missing/partial controls with remediation priority
- **Compatible Commands:** /EVIDENCE-PACK, /ACCEPTANCE-AUDIT
- **Conflicting Commands:** None
- **Output Requirements:** Control-by-control compliance gap matrix
- **Validation Criteria:** Never claims full compliance without verified evidence
- **Tool Requirements:** traceability_mapper, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /COMPLIANCE-GAP Audit project controls against internal secure-development baseline`

## /QA-SIGNOFF
- **Mode:** MODE-AUDITOR
- **Category:** Quality Sign-Off
- **Priority:** 96
- **Description:** Execute final QA readiness review verifying test execution, documentation alignment, config safety, and honest limitation disclosure.
- **Required Inputs:** release_candidate
- **Optional Inputs:** acceptance_criteria
- **Execution Workflow:**
  1. Confirm full test suite passed after last edit
  2. Verify README, docs, and .env.example match actual code
  3. Confirm unresolved limitations are documented transparently
- **Compatible Commands:** /FINAL-VERIFY, /RELEASE-GATE, /DIFF-VERIFY
- **Conflicting Commands:** None
- **Output Requirements:** QA sign-off checklist and defect status
- **Validation Criteria:** Zero failing or skipped critical tests
- **Tool Requirements:** verification_engine, test_runner
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /QA-SIGNOFF Perform final QA sign-off on GT-OMNI v1.0 deliverable`

## /TRACEABILITY-MAP
- **Mode:** MODE-AUDITOR
- **Category:** Traceability
- **Priority:** 91
- **Description:** Construct a bi-directional traceability matrix linking requirements -> implementation modules -> automated tests -> verification gates.
- **Required Inputs:** requirements_list
- **Optional Inputs:** repo_path
- **Execution Workflow:**
  1. Assign stable IDs to every requirement
  2. Link each requirement to implementing files/symbols and test cases
  3. Flag orphan requirements (untested) or dead code
- **Compatible Commands:** /ACCEPTANCE-AUDIT, /COMPLIANCE-GAP
- **Conflicting Commands:** None
- **Output Requirements:** Bi-directional traceability matrix
- **Validation Criteria:** 100% of requirements mapped or explicitly flagged as gap
- **Tool Requirements:** traceability_mapper, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /TRACEABILITY-MAP Map all 16 user-prompt sections to GT-OMNI files and tests`

## /LICENSE-CHECK
- **Mode:** MODE-AUDITOR
- **Category:** IP & Licensing
- **Priority:** 83
- **Description:** Audit declared project licenses and third-party dependency licenses for compatibility, attribution, and copyleft obligations.
- **Required Inputs:** project_manifests
- **Optional Inputs:** target_license
- **Execution Workflow:**
  1. Inspect pyproject.toml, LICENSE, and dependency metadata
  2. Flag restrictive or missing licenses
  3. Verify attribution requirements
- **Compatible Commands:** /DEP-AUDIT, /SUPPLY-CHAIN
- **Conflicting Commands:** None
- **Output Requirements:** License inventory and compatibility summary
- **Validation Criteria:** Unknown licenses flagged for legal review
- **Tool Requirements:** license_checker, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /LICENSE-CHECK Verify GT-OMNI MIT license and zero external license conflicts`

## /PRIVACY-DPIA
- **Mode:** MODE-AUDITOR
- **Category:** Privacy Review
- **Priority:** 85
- **Description:** Evaluate data flows for PII collection, minimization, retention limits, redaction, and unauthorized telemetry exposure.
- **Required Inputs:** data_flows
- **Optional Inputs:** jurisdiction_policy
- **Execution Workflow:**
  1. Catalog all personal or sensitive fields ingested or logged
  2. Enforce data minimization and log redaction
  3. Define retention caps and deletion paths
- **Compatible Commands:** /OBSERVE-STACK, /STORAGE-LOCK
- **Conflicting Commands:** None
- **Output Requirements:** Privacy impact and data-minimization checklist
- **Validation Criteria:** PII excluded from default logs and analytics
- **Tool Requirements:** code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /PRIVACY-DPIA Audit GT-OMNI local report exports for accidental sensitive-data retention`

## /CHANGE-AUDIT
- **Mode:** MODE-AUDITOR
- **Category:** Change Control
- **Priority:** 86
- **Description:** Review a release diff for scope discipline, secret hygiene, backward compatibility, rollback safety, and test currency.
- **Required Inputs:** change_set
- **Optional Inputs:** release_policy
- **Execution Workflow:**
  1. Verify changes align strictly with approved scope
  2. Check for leftover debug artifacts, temp files, or secrets
  3. Confirm rollback procedure and fresh test pass
- **Compatible Commands:** /DIFF-VERIFY, /RELEASE-GATE
- **Conflicting Commands:** None
- **Output Requirements:** Change-control audit report
- **Validation Criteria:** Scope creep or stale test runs flagged
- **Tool Requirements:** diff_inspector, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /CHANGE-AUDIT Audit final GT-OMNI workspace tree for stray scratch artifacts`

## /CONFIG-AUDIT
- **Mode:** MODE-AUDITOR
- **Category:** Configuration Hygiene
- **Priority:** 89
- **Description:** Audit settings, `.env.example`, timeouts, fail-closed flags, and path configs to ensure safe local defaults.
- **Required Inputs:** config_files
- **Optional Inputs:** security_baseline
- **Execution Workflow:**
  1. Verify unsafe execution flags default to false
  2. Ensure `.env.example` holds zero real secrets
  3. Check timeouts, iteration caps, and schema validity
- **Compatible Commands:** /SECRET-SCAN, /CONFIG-DRIFT
- **Conflicting Commands:** None
- **Output Requirements:** Configuration safety audit table
- **Validation Criteria:** Safe fail-closed defaults verified across all config files
- **Tool Requirements:** config_auditor, code_search
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /CONFIG-AUDIT Audit config/settings.yaml and .env.example for safe defaults`

## /EVIDENCE-PACK
- **Mode:** MODE-AUDITOR
- **Category:** Audit Packaging
- **Priority:** 88
- **Description:** Assemble a self-contained verification evidence package bundling test logs, gate verdicts, file inventories, and hashes.
- **Required Inputs:** audit_scope
- **Optional Inputs:** output_path
- **Execution Workflow:**
  1. Collect exact verbatim command outputs and gate statuses
  2. Compute file counts and integrity metadata
  3. Export structured Markdown and JSON evidence pack
- **Compatible Commands:** /FINAL-VERIFY, /FORENSIC-REPORT
- **Conflicting Commands:** None
- **Output Requirements:** Bundled Markdown/JSON audit evidence pack
- **Validation Criteria:** Only directly observed outputs included
- **Tool Requirements:** report_generator, verification_engine
- **Permission Requirements:** workspace_read, workspace_write
- **Example Usage:** `/MODE-AUDITOR /EVIDENCE-PACK Export complete GT-OMNI verification evidence bundle`

## /SLA-AUDIT
- **Mode:** MODE-AUDITOR
- **Category:** Service Accountability
- **Priority:** 78
- **Description:** Compare observed uptime, latency, and incident response timings against committed SLAs and contractual definitions.
- **Required Inputs:** telemetry_records
- **Optional Inputs:** sla_contract
- **Execution Workflow:**
  1. Verify measurement methodology and exclusion windows
  2. Compute actual uptime/latency percentiles from raw records
  3. Flag any SLA breach or unmeasured blind spot
- **Compatible Commands:** /SLO-BUDGET, /FACT-GATE
- **Conflicting Commands:** None
- **Output Requirements:** SLA adherence calculation and gap notes
- **Validation Criteria:** Exclusions and blind spots disclosed honestly
- **Tool Requirements:** data_analyzer
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /SLA-AUDIT Audit monthly incident response times against P1 SLA targets`

## /RELEASE-GATE
- **Mode:** MODE-AUDITOR
- **Category:** Go/No-Go Decision
- **Priority:** 98
- **Description:** Issue an objective Go / Conditional-Go / No-Go release decision grounded strictly in 7-Gate and test evidence.
- **Required Inputs:** verification_report
- **Optional Inputs:** release_criteria
- **Execution Workflow:**
  1. Inspect all 7 verification gates and QA sign-off
  2. Block Go if any critical defect, security flaw, or failed test remains
  3. State explicit conditions, residual risks, and unresolved limitations
- **Compatible Commands:** /FINAL-VERIFY, /QA-SIGNOFF, /TRUTH-LABEL
- **Conflicting Commands:** None
- **Output Requirements:** Formal Go/No-Go release gate verdict
- **Validation Criteria:** Decision strictly matches observed gate outcomes
- **Tool Requirements:** release_gate, verification_engine
- **Permission Requirements:** workspace_read
- **Example Usage:** `/MODE-AUDITOR /RELEASE-GATE Issue final Go/No-Go verdict for GT-OMNI v1.0 release`
