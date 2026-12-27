# GT-OMNI v1.0 Security Architecture & Boundaries

## 1. Non-Executing Command Parsing
- `core/command_parser.py` treats `/COMMAND` and `/MODE-*` directives strictly as structured metadata tokens.
- Shell metacharacters (`` ` ``, `$`, `;`, `|`, `&`, `<`, `>`) in user objectives trigger a parser warning and are treated purely as literal text—never passed to `os.system`, `subprocess(..., shell=True)`, `eval`, or `exec`.

## 2. Authorized Defensive Cybersecurity Boundaries
- `core/orchestration_engine.py` screens objectives for unsafe offensive intent (e.g., auth/sandbox bypass, credential theft, ransomware/exploit attacks), flags `blocked=True`, records a security notice, and surfaces the block in Gate 5 and Gate 7.
- Defensive workflows (`/SECURITY-AUDIT`, `/THREAT-MODEL`, `/SECRET-SCAN`, `/SOC-TRIAGE`, `/CHAIN-CUSTODY`, `/MALWARE-SANDBOX`, `/SAFE-LAB`) operate strictly within authorized defensive boundaries.

## 3. Secret Hygiene & Redaction
- Zero credentials or API keys are stored in source, config, prompts, or tests.
- `.env.example` provides blank/non-sensitive placeholders only; `.gitignore` excludes `.env`, `*.pem`, and `*.key`.
- `core/report_generator.py` provides `redact_secrets()`, scrubbing common API key, GitHub token, Google key, password, and private-key patterns before exporting Markdown, JSON, text, or portable prompts.

## 4. Safe Defaults
- `config/settings.yaml` sets `allow_shell_execution_from_commands: false`, `require_confirmation_for_destructive_actions: true`, `redact_secrets: true`, and `authorized_defensive_only: true`.
- `EnvironmentCapabilities.detect_local()` defaults `network_read_optional` and `live_llm_api` to `False`.
