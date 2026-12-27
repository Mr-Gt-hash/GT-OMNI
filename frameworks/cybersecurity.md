# GT-OMNI Authorized Defensive Cybersecurity Framework

## Purpose
Provide structured, strictly authorized defensive security workflows across AppSec, SOC, Forensics, Network, and DevSecOps.

## Authorization & Safety Boundaries
- **Defensive Only:** Supports threat modeling (`/THREAT-MODEL`), secure code review (`/SECURITY-AUDIT`, `/INPUT-HARDEN`), secret scanning (`/SECRET-SCAN`), vulnerability triage (`/VULN-TRIAGE`), SOC/SIEM (`/SOC-TRIAGE`, `/SIEM-RULE`, `/IR-PLAYBOOK`), digital forensics (`/CHAIN-CUSTODY`, `/SUPER-TIMELINE`), isolated static malware triage (`/MALWARE-SANDBOX`, `/BINARY-STRINGS`), and safe training labs (`/SAFE-LAB`).
- **No Offensive Abuse:** Refuses exploit development, credential harvesting, unauthorized scanning/access, or security control bypasses.
- **Confirmation Gate:** Consequential or destructive containment/remediation actions require explicit operator confirmation.
- **Secret Protection:** Never hardcode credentials; redact secret-like strings from reports and logs.
