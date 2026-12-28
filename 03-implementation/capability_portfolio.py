"""Deterministic capability-investment portfolio selection.

This is transparent decision support for architecture and strategy governance.
It is not a forecast, automated approval, valuation opinion or substitute for
management judgement.
"""
from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations
from math import isfinite


@dataclass(frozen=True)
class ScoringWeights:
    strategic_alignment: float = 0.35
    expected_benefit: float = 0.30
    urgency: float = 0.20
    risk_reduction: float = 0.15

    def __post_init__(self) -> None:
        values = (
            self.strategic_alignment,
            self.expected_benefit,
            self.urgency,
            self.risk_reduction,
        )
        if any(isinstance(value, bool) or not isinstance(value, (int, float))
               or not isfinite(value) or not 0 <= value <= 1 for value in values):
            raise ValueError("weights must be finite numbers between 0 and 1")
        if abs(sum(values) - 1.0) > 1e-9:
            raise ValueError("scoring weights must sum to 1.0")


@dataclass(frozen=True)
class Initiative:
    initiative_id: str
    name: str
    cost: float
    strategic_alignment: int
    expected_benefit: int
    urgency: int
    risk_reduction: int
    dependencies: tuple[str, ...] = ()
    mandatory: bool = False

    def __post_init__(self) -> None:
        if not isinstance(self.initiative_id, str) or not self.initiative_id.strip():
            raise ValueError("initiative_id is required")
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("initiative name is required")
        if isinstance(self.cost, bool) or not isinstance(self.cost, (int, float)) or not isfinite(self.cost) or self.cost <= 0:
            raise ValueError("cost must be a finite positive number")
        for field in ("strategic_alignment", "expected_benefit", "urgency", "risk_reduction"):
            value = getattr(self, field)
            if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 5:
                raise ValueError(f"{field} must be an integer from 1 to 5")
        if len(set(self.dependencies)) != len(self.dependencies):
            raise ValueError("dependencies must be unique")
        if self.initiative_id in self.dependencies:
            raise ValueError("an initiative cannot depend on itself")
        if type(self.mandatory) is not bool:
            raise ValueError("mandatory must be boolean")


@dataclass(frozen=True)
class PortfolioSelection:
    selected_ids: tuple[str, ...]
    total_cost: float
    budget: float
    total_score: float
    budget_utilisation: float


def _initiative_score(item: Initiative, weights: ScoringWeights) -> float:
    return (
        item.strategic_alignment * weights.strategic_alignment
        + item.expected_benefit * weights.expected_benefit
        + item.urgency * weights.urgency
        + item.risk_reduction * weights.risk_reduction
    )


def _validate_dependencies(items: dict[str, Initiative]) -> None:
    for item in items.values():
        unknown = set(item.dependencies) - set(items)
        if unknown:
            raise ValueError(f"{item.initiative_id}: unknown dependencies: {', '.join(sorted(unknown))}")

    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(identifier: str) -> None:
        if identifier in visiting:
            raise ValueError("initiative dependency cycle detected")
        if identifier in visited:
            return
        visiting.add(identifier)
        for dependency in items[identifier].dependencies:
            visit(dependency)
        visiting.remove(identifier)
        visited.add(identifier)

    for identifier in items:
        visit(identifier)


def select_capability_portfolio(
    initiatives: tuple[Initiative, ...],
    budget: float,
    weights: ScoringWeights = ScoringWeights(),
    max_initiatives: int = 20,
) -> PortfolioSelection:
    """Find the highest-scoring dependency-valid portfolio under a budget.

    Exhaustive enumeration is intentionally bounded to max_initiatives.
    Mandatory initiatives and their dependencies are always included.
    Ties are resolved by lower cost, then lexicographic initiative IDs.
    """
    if isinstance(budget, bool) or not isinstance(budget, (int, float)) or not isfinite(budget) or budget < 0:
        raise ValueError("budget must be a finite non-negative number")
    if isinstance(max_initiatives, bool) or not isinstance(max_initiatives, int) or max_initiatives < 1:
        raise ValueError("max_initiatives must be a positive integer")
    if not initiatives:
        raise ValueError("at least one initiative is required")
    if len(initiatives) > max_initiatives:
        raise ValueError(f"initiative count exceeds the exhaustive limit of {max_initiatives}")

    items = {item.initiative_id: item for item in initiatives}
    if len(items) != len(initiatives):
        raise ValueError("initiative identifiers must be unique")
    _validate_dependencies(items)

    mandatory = {item.initiative_id for item in initiatives if item.mandatory}

    def dependency_closure(selected: set[str]) -> set[str]:
        closure = set(selected)
        pending = list(selected)
        while pending:
            current = pending.pop()
            for dependency in items[current].dependencies:
                if dependency not in closure:
                    closure.add(dependency)
                    pending.append(dependency)
        return closure

    mandatory_closure = dependency_closure(mandatory)
    mandatory_cost = sum(items[key].cost for key in mandatory_closure)
    if mandatory_cost > budget:
        raise ValueError("mandatory initiatives and dependencies exceed the available budget")

    optional = sorted(set(items) - mandatory_closure)
    best_ids: tuple[str, ...] | None = None
    best_score = float("-inf")
    best_cost = float("inf")

    for count in range(len(optional) + 1):
        for chosen in combinations(optional, count):
            candidate = dependency_closure(mandatory_closure | set(chosen))
            cost = sum(items[key].cost for key in candidate)
            if cost > budget:
                continue
            score = sum(_initiative_score(items[key], weights) for key in candidate)
            identifiers = tuple(sorted(candidate))
            if (
                score > best_score + 1e-12
                or (abs(score - best_score) <= 1e-12 and cost < best_cost - 1e-12)
                or (
                    abs(score - best_score) <= 1e-12
                    and abs(cost - best_cost) <= 1e-12
                    and (best_ids is None or identifiers < best_ids)
                )
            ):
                best_ids, best_score, best_cost = identifiers, score, cost

    if best_ids is None:
        raise ValueError("no feasible portfolio satisfies the budget and dependencies")
    utilisation = 0.0 if budget == 0 else best_cost / budget * 100
    return PortfolioSelection(
        selected_ids=best_ids,
        total_cost=round(best_cost, 2),
        budget=float(budget),
        total_score=round(best_score, 4),
        budget_utilisation=round(utilisation, 2),
    )
