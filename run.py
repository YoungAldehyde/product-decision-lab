"""Print the reproducible fictional launch review."""

from decision_lab import Learner, Request, difference, experiment, launch, train


def main() -> None:
    request = Request(
        "Learning product lead",
        "Assigned learners finishing an exercise",
        "Assigned learners requesting support",
    )
    if missing := request.missing():
        raise SystemExit("Return the intake for: " + ", ".join(missing))
    ranking = train()
    learner = Learner("diagnose", 15, 1, frozenset())
    print("Product Decision Lab | fictional data")
    print("Intake ready:", request.owner)
    for policy in ("popularity", "contextual"):
        choice = ranking.recommend(learner, policy)
        print(
            f"Example suggestion ({policy}): {choice.name if choice else 'No eligible activity'}"
        )
    arms = experiment(ranking)
    print("\n| Policy | Assigned | Completed | Support requests |")
    print("| --- | ---: | ---: | ---: |")
    for policy, arm in arms.items():
        print(f"| {policy} | {arm.assigned:,} | {arm.completed:,} | {arm.support:,} |")
    estimates = {}
    for outcome in ("completed", "support"):
        effect = difference(arms["contextual"], arms["popularity"], outcome)
        estimates[outcome] = effect
        print(
            f"{outcome.title()} difference: {effect.difference * 100:+.2f} pp "
            f"(95% CI {effect.lower * 100:+.2f} to {effect.upper * 100:+.2f} pp)"
        )
    ship, reason = launch(estimates["completed"], estimates["support"])
    print("\n" + ("Ship" if ship else "Hold") + " in the fictional scenario. " + reason)


if __name__ == "__main__":
    main()
