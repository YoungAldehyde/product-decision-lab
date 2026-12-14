# Which practice exercise should a learning app recommend?

A learner has 15 minutes and wants to practice troubleshooting. Should the app suggest its most popular exercise or one that fits this learner's goal?

This is a **fictional product exercise**. The simulator gives a matching exercise a 33 percentage point advantage before time constraints. The useful question is whether the launch rule would catch a downside, such as extra support requests. The size of the simulated gain follows from those assumptions.

[Review the launch criteria](docs/evaluation.md) · [Check the automated tests](https://github.com/YoungAldehyde/product-decision-lab/actions)

## See the recommendation

The app first removes exercises they already finished, exercises above their skill level, and exercises that take too long. Both rules choose from the same remaining exercises.

| Rule | What the learner sees | Why |
| --- | --- | --- |
| A. Popularity | Outline a brief | It has the most completions in the training data among exercises this learner can do. |
| B. Learner's goal | Check a worksheet | It has a better estimated completion rate for learners with this goal. |

## Would I release rule B?

![Simulated completion and support rates by recommendation rule](docs/experiment.svg)

| Simulated outcome | A. Popularity | B. Learner's goal |
| --- | ---: | ---: |
| Learners randomly assigned | 1,800 | 1,800 |
| Finished an exercise | 655 (36.4%) | 817 (45.4%) |
| Asked for support | 67 (3.7%) | 67 (3.7%) |

**Rule B clears both gates in the simulation.** Completion was 9.0 percentage points higher. The 95% confidence interval ran from +5.8 to +12.2 points. The upper 95% confidence bound for extra support requests was 1.24 percentage points, below the 3-point limit.

The two support counts happen to match for the fixed random seed. The release rule uses the upper confidence bound, so even a tie can block rollout when the sample is small.

## Reproduce the example

Use Python 3.10 or newer.

```sh
python run.py
python -m unittest -v
```

## 한국어 요약

15분 안에 한 가지 문제를 풀려는 학습자에게 인기 과제와 목표에 맞는 과제 중 무엇을 추천할지 결정하는 예제입니다. 가상 데이터 생성 단계에서 목표가 맞으면 완료할 확률이 높아지도록 설정했습니다. 완료율이 올라도 고객 문의가 늘어날 가능성이 크면 출시를 보류하도록 설계했습니다.
