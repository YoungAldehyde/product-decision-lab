"""Recommendation eligibility, randomized evaluation, and an intake gate."""

from collections import Counter
from dataclasses import dataclass
from math import sqrt
from random import Random

GOALS = ("compose", "diagnose", "present")
SUPPORT_MARGIN = 0.03


@dataclass(frozen=True)
class Activity:
    name: str
    goal: str
    minutes: int
    level: int


CATALOG = (
    Activity("Outline a brief", "compose", 9, 1),
    Activity("Revise a proposal", "compose", 18, 2),
    Activity("Check a worksheet", "diagnose", 10, 1),
    Activity("Explain an anomaly", "diagnose", 19, 2),
    Activity("Tell a short story", "present", 12, 1),
    Activity("Deliver a lightning talk", "present", 16, 2),
)


@dataclass(frozen=True)
class Learner:
    goal: str
    minutes: int
    level: int
    completed: frozenset[str]


@dataclass(frozen=True)
class Request:
    owner: str
    primary: str
    guardrail: str

    def missing(self) -> tuple[str, ...]:
        fields = {
            "owner": self.owner,
            "primary metric": self.primary,
            "guardrail": self.guardrail,
        }
        return tuple(name for name, value in fields.items() if not value.strip())


@dataclass(frozen=True)
class Arm:
    assigned: int
    completed: int
    support: int


@dataclass(frozen=True)
class Estimate:
    difference: float
    lower: float
    upper: float


def eligible(learner: Learner) -> tuple[Activity, ...]:
    return tuple(
        a
        for a in CATALOG
        if a.minutes <= learner.minutes
        and a.level <= learner.level
        and a.name not in learner.completed
    )


def make_learner(random: Random) -> Learner:
    goal = random.choices(GOALS, weights=(6, 3, 2))[0]
    done = frozenset(a.name for a in CATALOG if random.random() < 0.13)
    return Learner(
        goal, random.choice((8, 12, 15, 22, 26)), random.choice((1, 2)), done
    )


def simulate(
    learner: Learner, activity: Activity | None, random: Random
) -> tuple[bool, bool]:
    if activity is None:
        return False, False
    relevant = activity.goal == learner.goal
    tight = learner.minutes - activity.minutes < 3
    completion = 0.29 + 0.33 * relevant - 0.11 * tight
    support = 0.045 + 0.027 * tight + 0.012 * (activity.level > 1)
    return random.random() < completion, random.random() < support


class Ranking:
    """Learn simple baselines from randomized practice logs."""

    def __init__(self) -> None:
        self.activity_count = Counter()
        self.activity_completed = Counter()
        self.goal_count = Counter()
        self.goal_completed = Counter()

    def record(self, learner: Learner, choice: Activity, completed: bool) -> None:
        key = (learner.goal, choice.name)
        self.activity_count[choice.name] += 1
        self.activity_completed[choice.name] += completed
        self.goal_count[key] += 1
        self.goal_completed[key] += completed

    def contextual_value(self, learner: Learner, choice: Activity) -> float:
        key = (learner.goal, choice.name)
        activity_mean = (self.activity_completed[choice.name] + 1) / (
            self.activity_count[choice.name] + 2
        )
        prior_weight = 18
        return (self.goal_completed[key] + prior_weight * activity_mean) / (
            self.goal_count[key] + prior_weight
        )

    def recommend(self, learner: Learner, policy: str) -> Activity | None:
        options = eligible(learner)
        if policy == "popularity":
            return max(
                options,
                key=lambda a: (self.activity_completed[a.name], -a.minutes),
                default=None,
            )
        if policy == "contextual":
            return max(
                options,
                key=lambda a: (self.contextual_value(learner, a), -a.minutes),
                default=None,
            )
        raise ValueError("Unknown recommendation policy")


def train(seed: int = 712, learners: int = 2800) -> Ranking:
    ranking = Ranking()
    random = Random(seed)
    for _ in range(learners):
        learner = make_learner(random)
        choices = eligible(learner)
        if choices:
            choice = random.choice(choices)
            completed, _ = simulate(learner, choice, random)
            ranking.record(learner, choice, completed)
    return ranking


def experiment(
    ranking: Ranking, learners_per_arm: int = 1800, seed: int = 893
) -> dict[str, Arm]:
    if learners_per_arm < 2:
        raise ValueError("Each arm needs at least two learners")
    random = Random(seed)
    policies = ("popularity", "contextual")
    assignments = list(policies) * learners_per_arm
    random.shuffle(assignments)
    totals = {policy: [0, 0, 0] for policy in policies}
    for policy in assignments:
        learner = make_learner(random)
        completed, support = simulate(
            learner, ranking.recommend(learner, policy), random
        )
        totals[policy][0] += 1
        totals[policy][1] += completed
        totals[policy][2] += support
    return {policy: Arm(*values) for policy, values in totals.items()}


def difference(treated: Arm, control: Arm, outcome: str) -> Estimate:
    if outcome not in ("completed", "support"):
        raise ValueError("Unknown outcome")
    a, b = (
        getattr(treated, outcome) / treated.assigned,
        getattr(control, outcome) / control.assigned,
    )
    effect = a - b
    margin = 1.96 * sqrt(
        a * (1 - a) / treated.assigned + b * (1 - b) / control.assigned
    )
    return Estimate(effect, effect - margin, effect + margin)


def launch(completion: Estimate, support: Estimate) -> tuple[bool, str]:
    if completion.lower <= 0:
        return False, "Completion improvement remains uncertain."
    if support.upper >= SUPPORT_MARGIN:
        return False, "A support increase beyond the allowed margin remains plausible."
    return True, "Completion improves and the support guardrail clears."
