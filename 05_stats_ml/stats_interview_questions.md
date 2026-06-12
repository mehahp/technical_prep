# Statistics & ML Rounds — Turn Your Strength Into a Weapon

You will likely *know* everything in this file. The interview skill is different:
**explain each concept out loud, in under 2 minutes, to a smart non-statistician.**
Knowing it and performing it under pressure are separate skills. Practice the
performance: pick a card, start a 2-minute timer, talk to the wall.

## Probability & statistics — the canonical questions

1. Explain a p-value to a product manager. (No "probability the null is true"!)
2. What is a confidence interval, and what does 95% actually refer to?
3. Type I vs Type II error; how do α, power, effect size, and n trade off?
4. Central Limit Theorem — what it says, why it matters, when it fails.
5. Bayes' theorem — and the classic disease-testing base-rate question.
6. Expected value puzzles: dice games, "how many flips until HH", coupon collector.
7. Simpson's paradox with a concrete example (admissions, batting averages).
8. Correlation vs causation; what confounding is; how randomization fixes it.
9. MLE vs MAP / frequentist vs Bayesian — one crisp paragraph each.
10. When the mean misleads (skew, outliers) and what to use instead.

## A/B testing — the highest-frequency DS interview area

Be ready to run the whole lifecycle out loud:
1. **Design:** hypothesis, primary metric (one!), guardrail metrics, randomization unit.
2. **Sizing:** power analysis — what inputs do you need? (baseline, MDE, α, power.)
3. **Validity threats:** novelty effects, network interference, peeking,
   multiple comparisons, sample-ratio mismatch (know what SRM is and how to detect it).
4. **Analysis:** t-test vs proportion test; what if the metric is heavy-tailed?
   (CUPED / winsorizing / bootstrapping — name-drop with understanding.)
5. **The judgment call:** "Significant but tiny lift, or flat primary with a guardrail
   regression — ship it?" They're testing decision-making, not formulas.

## ML concepts — intuition level (DS generalist bar)

1. Bias–variance tradeoff, with a picture you can draw.
2. Overfitting: how to detect (train/val gap) and fix (regularization, more data,
   simpler model, early stopping).
3. Regularization: L1 vs L2, and why L1 induces sparsity (you can explain the
   geometry better than most candidates — use that).
4. Logistic regression end-to-end: loss, interpretation of coefficients, why not MSE.
5. Trees → random forests → gradient boosting: what each adds.
6. Classification metrics: precision/recall/F1/AUC — and *which one for which
   business problem* (fraud vs spam vs medical screening).
7. Imbalanced classes: metrics first, then resampling/weights.
8. Cross-validation; why time-series CV must not shuffle (leakage).
9. Feature leakage: the #1 real-world modeling failure — give an example.
10. "How would you build a model to predict churn?" — practice the full 5-minute
    structured answer: problem framing → data → features → model → evaluation →
    deployment/monitoring.

## Your unfair advantage

Most DS candidates are engineers with shallow statistics. When a question touches
assumptions, inference, experimental design, or uncertainty, **slow down and go
deep** — that's where you out-score everyone. The goal of the coding prep is simply
to keep you in the game long enough for these rounds to win you the offer.
