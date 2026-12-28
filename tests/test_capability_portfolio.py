import pytest

from capability_portfolio import (
    Initiative,
    ScoringWeights,
    select_capability_portfolio,
)


def item(identifier, cost, score=3, **updates):
    values = {
        "initiative_id": identifier,
        "name": identifier.title(),
        "cost": cost,
        "strategic_alignment": score,
        "expected_benefit": score,
        "urgency": score,
        "risk_reduction": score,
    }
    values.update(updates)
    return Initiative(**values)


def test_selects_highest_scoring_dependency_valid_portfolio():
    initiatives = (
        item("foundation", 30, 5),
        item("erp", 50, 5, dependencies=("foundation",)),
        item("training", 20, 3),
        item("nice_to_have", 60, 2),
    )
    result = select_capability_portfolio(initiatives, budget=80)
    assert result.selected_ids == ("erp", "foundation")
    assert result.total_cost == 80
    assert result.budget_utilisation == 100


def test_mandatory_initiatives_and_dependencies_are_always_included():
    initiatives = (
        item("identity", 20, 2),
        item("regulatory", 30, 4, dependencies=("identity",), mandatory=True),
        item("optional", 50, 5),
    )
    result = select_capability_portfolio(initiatives, budget=50)
    assert result.selected_ids == ("identity", "regulatory")


def test_budget_must_cover_mandatory_dependency_closure():
    initiatives = (
        item("base", 40),
        item("critical", 30, mandatory=True, dependencies=("base",)),
    )
    with pytest.raises(ValueError, match="mandatory initiatives"):
        select_capability_portfolio(initiatives, budget=60)


def test_unknown_dependencies_and_cycles_are_rejected():
    with pytest.raises(ValueError, match="unknown dependencies"):
        select_capability_portfolio((item("a", 10, dependencies=("missing",)),), budget=10)
    with pytest.raises(ValueError, match="cycle"):
        select_capability_portfolio(
            (item("a", 10, dependencies=("b",)), item("b", 10, dependencies=("a",))),
            budget=20,
        )


def test_weights_budget_and_initiative_limit_are_validated():
    with pytest.raises(ValueError, match="sum to 1.0"):
        ScoringWeights(0.5, 0.2, 0.2, 0.2)
    with pytest.raises(ValueError, match="budget"):
        select_capability_portfolio((item("a", 10),), budget=-1)
    with pytest.raises(ValueError, match="exhaustive limit"):
        select_capability_portfolio((item("a", 10), item("b", 10)), budget=20, max_initiatives=1)


def test_ties_resolve_deterministically_by_cost_then_identifier():
    initiatives = (item("b", 10, 4), item("a", 10, 4))
    first = select_capability_portfolio(initiatives, budget=10)
    second = select_capability_portfolio(tuple(reversed(initiatives)), budget=10)
    assert first == second
    assert first.selected_ids == ("a",)


def test_initiative_input_rejects_non_positive_cost_and_invalid_rating():
    with pytest.raises(ValueError, match="positive"):
        item("bad", 0)
    with pytest.raises(ValueError, match="integer from 1 to 5"):
        item("bad", 10, 6)
