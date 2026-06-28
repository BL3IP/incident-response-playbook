# Tabletop Exercise — Ransomware at "Northwind Trading"

A discussion-based exercise to test the [ransomware playbook](../playbooks/ransomware-playbook.md).
Based on the format of [CISA Tabletop Exercise Packages](https://www.cisa.gov/resources-tools/services/cisa-tabletop-exercise-packages).

- **Duration:** 60–90 minutes
- **Participants:** Incident Commander, SOC analyst, IT/Infra, Legal/Comms, CISO/Exec
- **Facilitator goal:** exercise decisions, not technical perfection. Capture gaps.

## Scenario
Northwind Trading is a 600-person logistics company. It is **08:10 on a Monday**.

## Injects (reveal one at a time)
**Inject 1 — Detection.** The helpdesk gets 5 calls: users can't open shared files; filenames now
end `.lockd` and each folder has a `READ_ME.txt` ransom note demanding 4 BTC.
- *Q:* Who declares the incident? What severity (run the calculator)? Who is notified first?

**Inject 2 — Scope.** EDR shows the file server + 30 workstations encrypting. A new domain-admin
account `svc_backup2` was created at 02:14. The backup server shows shadow copies were deleted.
- *Q:* What do you isolate, and how (quarantine vs power-off)? How do you protect remaining backups?
  Who can authorize pulling the network?

**Inject 3 — Entry vector.** Logs show the initial access was an exposed RDP host with a weak
password, 6 days ago. Data may have been exfiltrated before encryption ("double extortion").
- *Q:* Does possible exfiltration change your obligations (regulators, customers, insurance)?
  Evidence preservation?

**Inject 4 — Pressure.** The attacker emails: "Pay in 48h or we leak 200GB of customer data."
Operations are down; sales is escalating to the CEO.
- *Q:* Who decides on payment? What's the legal/sanctions risk? What's your recovery ETA from
  backups? What's the external communications plan?

**Inject 5 — Recovery.** Clean backups exist for the file server but are 26 hours old.
- *Q:* Acceptable data loss (RPO)? Order of restoration? How do you prevent re-infection?

## After-Action
Capture: what worked, what was missing (decision authority, contacts, backup testing, comms),
and 3–5 concrete remediation actions with owners + due dates. Feed back into the playbook.
