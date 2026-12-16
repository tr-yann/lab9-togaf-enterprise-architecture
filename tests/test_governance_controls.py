from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_architecture_retention_is_not_misrepresented_as_a_dora_rule():
    doc = (ROOT / "03-implementation/security-reference-architecture_en.md").read_text(encoding="utf-8")
    assert "not a blanket DORA retention rule" in doc
    assert "risk-based schedule" in doc


def test_saas_expedited_review_has_explicit_risk_gates():
    doc = (ROOT / "03-implementation/security-reference-architecture_en.md").read_text(encoding="utf-8")
    assert "no automatic approval" in doc
    assert "Higher-risk, critical or sensitive-data services require full architecture" in doc
