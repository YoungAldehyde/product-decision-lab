# Launch brief

The fictional learning platform wants to recommend one practice exercise at the start of a learning session. A learner can have a time limit, a stated learning goal, and previously completed exercises. Ranking an activity the learner cannot attempt is a product failure even when the model gives it a high score.

## Intake and ownership

| Field | This request |
| --- | --- |
| Decision | Promote the contextual ranking policy or retain the popularity policy |
| Owner | Learning product lead |
| Primary metric | Completed one exercise during the assigned session, per assigned learner |
| Guardrail | Requested support during the assigned session, per assigned learner |
| Routing | A request missing an owner, primary metric, or guardrail returns to the requester |

## Evaluation design

- Train on a separate generated cohort whose eligible suggestions are sampled uniformly. The popularity baseline counts completed exercises. The contextual ranker estimates goal-specific completion frequency and shrinks sparse estimates toward the activity-wide rate.
- Randomize new learners 1:1 to policies after the intake gate. The same eligibility rules apply to both arms. Learners without eligible activities stay in their assigned denominator.
- Report absolute percentage-point differences and two-sided 95% intervals. Ship only if the entire completion interval is above zero and the upper end of the support interval is below a three-percentage-point increase. This margin is a design choice for the fictional example.
- This run fixes its sample size and seed to make the example reproducible. A real rollout would size the trial for its target detectable effect and guardrail, check assignment integrity and measurement maturity, and review segments before expanding access.

The generated experiments demonstrate decision rules and reproducibility. They provide no evidence for a live service.
