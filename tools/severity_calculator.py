"""severity_calculator — map an incident's impact + urgency to a SEV tier, SLA, and comms.

Zero dependencies. Implements an ITIL-style impact x urgency model so triage is consistent
and defensible.

Usage:
    python severity_calculator.py <impact> <urgency>
    e.g. python severity_calculator.py critical high
    (impact/urgency one of: low, medium, high, critical)
"""
from __future__ import annotations

import sys

LEVELS = {"low": 1, "medium": 2, "high": 3, "critical": 4}

SLA = {
    "SEV1": "15 minutes",
    "SEV2": "1 hour",
    "SEV3": "4 hours",
    "SEV4": "1 business day",
}
COMMS = {
    "SEV1": "Activate IR team + exec/CISO bridge; hourly stakeholder updates",
    "SEV2": "Notify IR lead + service owner; updates every 4 hours",
    "SEV3": "Assign to on-call analyst; daily update",
    "SEV4": "Track as a ticket; close in normal queue",
}


def severity(impact: str, urgency: str) -> str:
    score = LEVELS[impact.lower()] + LEVELS[urgency.lower()]  # 2..8
    if score >= 7:
        return "SEV1"
    if score >= 5:
        return "SEV2"
    if score >= 3:
        return "SEV3"
    return "SEV4"


def triage(impact: str, urgency: str) -> dict:
    sev = severity(impact, urgency)
    return {"severity": sev, "response_sla": SLA[sev], "communications": COMMS[sev]}


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 2 or argv[0].lower() not in LEVELS or argv[1].lower() not in LEVELS:
        print(__doc__)
        return 2
    t = triage(argv[0], argv[1])
    print(f"Impact={argv[0]} Urgency={argv[1]} -> {t['severity']}")
    print(f"  Response SLA : {t['response_sla']}")
    print(f"  Comms        : {t['communications']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
