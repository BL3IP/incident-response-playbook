import pytest

from severity_calculator import severity, triage


@pytest.mark.parametrize("impact,urgency,expected", [
    ("critical", "critical", "SEV1"),  # 8
    ("critical", "high", "SEV1"),      # 7
    ("high", "high", "SEV2"),          # 6
    ("medium", "high", "SEV2"),        # 5
    ("medium", "medium", "SEV3"),      # 4
    ("low", "medium", "SEV3"),         # 3
    ("low", "low", "SEV4"),            # 2
])
def test_severity_matrix(impact, urgency, expected):
    assert severity(impact, urgency) == expected


def test_triage_has_sla_and_comms():
    t = triage("critical", "critical")
    assert t["severity"] == "SEV1"
    assert t["response_sla"] == "15 minutes"
    assert "CISO" in t["communications"]


def test_case_insensitive():
    assert severity("CRITICAL", "Critical") == "SEV1"
