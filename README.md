# Which practice exercise should a learning app recommend?

**Product Decision Lab** is a small A/B test for a fictional learning app. It compares two ways to choose one exercise for a learner with limited time.

In the simulation, goal-based suggestions raised exercise completion from 36.4% to 45.4%. Support requests stayed at 3.7% in both groups. Scroll down to see a specific recommendation and the evidence for the release decision. Run the example with `python run.py` using only the Python standard library.

## See the recommendation

Say a learner has ten minutes and wants to practice diagnosing a problem. The app first removes exercises they already finished, exercises above their skill level, and exercises that take too long. Both rules choose from the same remaining exercises.

| Rule | What the learner sees | Why |
| --- | --- | --- |
| A. Popularity | Outline a brief | It has the most completions in the training data among exercises this learner can do. |
| B. Learner's goal | Check a worksheet | It has a better estimated completion rate for learners with this goal. |

## Would I release rule B?

| Simulated outcome | A. Popularity | B. Learner's goal |
| --- | ---: | ---: |
| Learners randomly assigned | 1,800 | 1,800 |
| Finished an exercise | 655 (36.4%) | 817 (45.4%) |
| Asked for support | 67 (3.7%) | 67 (3.7%) |

**Decision in the simulation. Roll out rule B.** Completion was 9.0 percentage points higher. The 95% confidence interval ran from +5.8 to +12.2 points. Support requests stayed within the limit set before the test.

I built the eligibility filter and ranking rules, generated separate training and test groups, and turned the decision criteria into runnable checks. The [evaluation notes](docs/evaluation.md) explain how I counted results and when I would hold the rollout.

## Reproduce the example

Use Python 3.10 or newer.

```sh
python run.py
python -m unittest -v
```

## 한국어 요약

가상의 학습 앱에서 **인기 있는 연습을 추천할 때**와 **사용자의 목표에 맞는 연습을 추천할 때**를 비교했습니다. 10분 안에 문제 진단을 연습하고 싶은 사용자라면, 한 방식은 인기 과제를 보여주고 다른 방식은 그 목표에 맞는 과제를 골라줍니다. 가상 사용자 3,600명으로 실험한 결과, 목표에 맞춘 추천은 완료율이 36.4%에서 45.4%로 높아졌고 문의율은 두 그룹 모두 3.7%였습니다. 이 예제는 추천을 설계하고, 실험 기준을 정하고, 그 결과로 출시를 판단하는 과정을 보여줍니다.
