import unittest

from decision_lab import (
    Estimate,
    Learner,
    Request,
    difference,
    eligible,
    experiment,
    launch,
    train,
)


class DecisionLabTests(unittest.TestCase):
    def test_intake_requires_owner_primary_metric_and_guardrail(self):
        self.assertEqual(
            Request("Lead", "", "   ").missing(), ("primary metric", "guardrail")
        )
        self.assertFalse(Request("Lead", "Completion", "Support").missing())

    def test_both_policies_observe_eligibility_and_can_abstain(self):
        learner = Learner("compose", 12, 1, frozenset({"Outline a brief"}))
        options = eligible(learner)
        self.assertTrue(options)
        model = train()
        for policy in ("popularity", "contextual"):
            choice = model.recommend(learner, policy)
            self.assertIn(choice, options)
            self.assertIsNone(
                model.recommend(Learner("compose", 1, 1, frozenset()), policy)
            )

    def test_holdout_assignment_counts_every_learner_and_replays_exactly(self):
        ranking = train()
        first = experiment(ranking, 61)
        self.assertEqual(first, experiment(ranking, 61))
        for arm in first.values():
            self.assertEqual(arm.assigned, 61)
            self.assertTrue(0 <= arm.completed <= arm.assigned)
            self.assertTrue(0 <= arm.support <= arm.assigned)

    def test_decision_respects_both_outcome_intervals(self):
        completion = Estimate(0.06, 0.02, 0.10)
        self.assertTrue(launch(completion, Estimate(0.01, -0.01, 0.02))[0])
        self.assertFalse(launch(completion, Estimate(0.02, 0.01, 0.031))[0])
        self.assertFalse(
            launch(Estimate(0.01, -0.02, 0.04), Estimate(0.01, -0.01, 0.02))[0]
        )
        arms = experiment(train())
        estimate = difference(arms["contextual"], arms["popularity"], "completed")
        self.assertLessEqual(estimate.lower, estimate.difference)
        self.assertLessEqual(estimate.difference, estimate.upper)


if __name__ == "__main__":
    unittest.main()
