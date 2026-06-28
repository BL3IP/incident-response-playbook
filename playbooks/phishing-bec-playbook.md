# Incident Response Playbook — Phishing / Business Email Compromise (BEC)

Aligned to **NIST SP 800-61**. **Scope:** reported phishing email, credential harvesting, or
suspected mailbox compromise / fraudulent wire request.

## Detection & Analysis
- Sources: user report, secure email gateway alert, impossible-travel / new-MFA-device alert,
  inbox-rule creation, mass external forwarding.
- Analyze the email headers + URLs + attachments (see project `06-phishing-email-analysis`).
  Extract IOCs (sender, URLs, hashes) — feed to `iocsift`.
- Determine if credentials were entered / mailbox accessed. Check sign-in logs for the user.

## Containment
- Reset the user's password + **revoke all active sessions/tokens**; re-enroll MFA.
- Remove malicious inbox rules / forwarding; quarantine the message tenant-wide (purge).
- Block sender domain/URLs at the gateway; add IOCs to blocklists.
- For BEC wire fraud: **immediately** contact the bank to recall/freeze the transfer.

## Eradication & Recovery
- Confirm no persistence (OAuth app grants, app passwords, mail rules). Revoke rogue OAuth consents.
- Restore normal mail flow; monitor the account closely for 30 days.

## Post-Incident
- Targeted awareness follow-up; tune detections (new sender patterns, consent-phishing).
- If financial/PII loss: legal + regulatory notification per guidance.

> Related: consent-phishing hardening is covered in project `15-oauth-consent`.
