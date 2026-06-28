# 17 — Incident Response Playbook + Tabletop

[![CI](https://github.com/BL3IP/incident-response-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/BL3IP/incident-response-playbook/actions/workflows/ci.yml)

Production-style **incident response playbooks** (NIST SP 800-61 lifecycle), a **tabletop
exercise** to test them, and a tested **incident-severity classifier** for consistent triage.

## Goal
Demonstrate the ability to plan and run incident response end-to-end: documented playbooks,
a runnable tabletop, and a tool that makes severity/SLA decisions repeatable.

## What's inside
| Path | What it is |
|------|-----------|
| [`playbooks/ransomware-playbook.md`](./playbooks/ransomware-playbook.md) | Full NIST 800-61 ransomware playbook + RACI |
| [`playbooks/phishing-bec-playbook.md`](./playbooks/phishing-bec-playbook.md) | Phishing / Business Email Compromise playbook |
| [`tabletop/ransomware-tabletop-exercise.md`](./tabletop/ransomware-tabletop-exercise.md) | 5-inject CISA-style tabletop + after-action (**fictional "Northwind Trading" training scenario**) |
| [`tools/severity_calculator.py`](./tools/severity_calculator.py) | Impact × urgency → SEV tier, SLA, comms |

References: [counteractive IR plan template](https://github.com/counteractive/incident-response-plan-template),
[CISA tabletop packages](https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages).

## Exact Setup Commands
```powershell
cd C:\Users\banlv\cyber\17-ir-playbook
& "C:\Users\banlv\AppData\Local\Programs\Python\Python312\python.exe" -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest
.\.venv\Scripts\python.exe -m pytest tools\ -q
.\.venv\Scripts\python.exe tools\severity_calculator.py critical high
```

## Proof It Works
**9/9 tests pass.** Severity classifier example:
```
Impact=critical Urgency=high -> SEV1
  Response SLA : 15 minutes
  Comms        : Activate IR team + exec/CISO bridge; hourly stakeholder updates
```
The classifier implements an ITIL-style impact×urgency matrix (SEV1–SEV4) with response SLAs and
communication requirements, so triage is consistent and defensible.

## Screenshots
See [`./screenshots/`](./screenshots). Add: the `9 passed` output and a severity-calculator run.

## My Custom Extensions
- Two complete, lifecycle-aligned playbooks (ransomware + phishing/BEC) with a RACI.
- A facilitator-ready **tabletop** with staged injects and an after-action template.
- A **tested severity tool** that turns triage into a repeatable decision (most IR repos are
  docs only) — and it cross-references the related projects (`06-phishing`, `15-oauth`, Sigma/YARA).

## Resume Bullet Points
- Authored NIST SP 800-61-aligned incident response playbooks (ransomware, phishing/BEC) with
  clear RACI and pre-authorized containment actions.
- Designed and facilitated a 5-inject ransomware **tabletop exercise** with an after-action review.
- Built a tested incident **severity/SLA classifier** (impact × urgency → SEV1–4) for consistent
  triage and escalation.

## Next-Level Ideas
- Add playbooks for cloud account compromise and insider threat.
- Auto-generate an incident timeline / war-room status from the severity tool.
- Integrate IOC enrichment (`iocsift`) and detection rules (Sigma) into the detection steps.

---
status: ✅ complete & tested
```
✅ PROJECT COMPLETE & FULLY TESTED in its isolated folder. All works. Ready for portfolio.
```
