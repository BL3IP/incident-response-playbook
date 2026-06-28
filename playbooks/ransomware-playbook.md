# Incident Response Playbook — Ransomware

Aligned to **NIST SP 800-61** (Preparation → Detection & Analysis → Containment, Eradication &
Recovery → Post-Incident) and the [counteractive IR plan template](https://github.com/counteractive/incident-response-plan-template).

**Scope:** suspected or confirmed ransomware (file encryption, ransom note, mass file changes).
**Severity:** typically **SEV1** (use [`../tools/severity_calculator.py`](../tools/severity_calculator.py)).

## 1. Preparation (before an incident)
- Maintain offline, immutable, **restore-tested** backups (3-2-1).
- Asset inventory + network diagram; known-good golden images.
- EDR deployed; centralized logging; IR contacts (legal, comms, cyber-insurance, law enforcement).
- Pre-authorized containment actions (who can isolate a host / pull the network).

## 2. Detection & Analysis
- **Triage signals:** EDR ransomware behavior alert, mass file-rename/extension change, ransom
  note files, spike in failed logons / new admin accounts, backup deletion (`vssadmin delete shadows`).
- Confirm scope: which hosts, which shares, which accounts. Identify **patient zero** and entry
  vector (phishing, exposed RDP/VPN, exploited CVE).
- Classify severity (impact × urgency) and declare the incident; start the timeline log.
- **Preserve evidence** (memory, disk images, logs) before remediation if litigation/insurance likely.

## 3. Containment
- **Short-term:** isolate affected hosts (network quarantine, not power-off — preserves memory).
  Disable compromised accounts; block C2 IOCs at firewall/EDR; revoke VPN sessions.
- Protect backups (take them offline / verify immutability) — attackers target backups first.
- **Long-term:** segment the network, force enterprise-wide credential reset for impacted scope.

## 4. Eradication
- Remove malware/persistence (services, scheduled tasks, run keys) via EDR; rebuild from golden
  images where integrity is uncertain.
- Patch the exploited entry vector; rotate all potentially exposed secrets/keys.

## 5. Recovery
- Restore from clean backups to **rebuilt** systems; validate integrity before reconnecting.
- Phased return to production with heightened monitoring; watch for re-infection / dormant persistence.
- **Do not pay** without legal/exec/insurance/law-enforcement consultation (payment ≠ guaranteed
  recovery and may carry legal/sanctions risk).

## 6. Post-Incident
- Within ~2 weeks: lessons-learned review; root cause; update controls and this playbook.
- Report as required (regulators, customers, cyber-insurance) per legal guidance.
- Track remediation items to closure; feed IOCs into detections (Sigma/YARA).

## Roles (RACI)
| Role | Responsibility |
|------|----------------|
| Incident Commander | Owns the response, decisions, declares severity |
| SOC/Analyst | Detection, triage, forensics |
| Infra/IT | Isolation, rebuilds, restores |
| Legal/Comms | Regulatory, customer, PR, law enforcement |
| CISO/Exec | Risk decisions (payment, disclosure), resourcing |
