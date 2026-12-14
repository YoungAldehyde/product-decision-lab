# Product Decision Lab

Can personalized practice suggestions help learners finish a useful exercise without creating more support work?

This is an independent, fictional case study. The records, product, catalog, assignment, and results are generated locally from a fixed seed. The exercise starts with a request, moves through an eligible recommendation and a randomized rollout, and ends with a written launch decision.

## Run it

```sh
python run.py
python -m unittest -v
```

Python 3.10 or newer is enough. The command prints the recommendation example, assignment counts, absolute completion lift, its confidence interval, the support guardrail, and the resulting decision. A clean run needs no credentials, downloads, or dependency installation.

## What the decision covers

| Step | Implementation |
| --- | --- |
| Intake | Record the decision, owner, primary metric, and guardrail before comparing variants. The intake gate holds requests that lack one of these. |
| Candidate eligibility | Exclude completed activities and activities above the learner's level or available time. Both ranking policies use the same filter. |
| Ranking | Compare catalog popularity with historical completion rates for the learner's stated goal. Apply shrinkage for sparse goal–activity pairs. |
| Evaluation | Build rankings with one synthetic learner cohort. Randomly assign a separate cohort to the two policies, and count outcomes for every assignment. |
| Rollout | Require a positive lower confidence bound for completion lift and an upper confidence bound below the allowed increase in support requests. |

The randomized comparison estimates the effect of assigning a **recommendation policy** under the simulator. It does not identify the causal effect of completing any one exercise. The interval uses a normal approximation for a difference in independent proportions. The demo is designed around a single final evaluation, with no repeated interim testing. Details are in [the evaluation brief](docs/evaluation.md).

## 한국어 요약

가상의 학습 서비스에서 추천 후보 선정부터 실험 접수·배정·출시 판단까지 연결했습니다. 신규 학습자에게 어떤 연습을 제시할지 두 정책을 비교하고, 완료율이 개선되어도 지원 요청이 기준을 넘으면 출시를 보류합니다. 데이터와 결과는 모두 이 예제를 위해 생성했습니다.
