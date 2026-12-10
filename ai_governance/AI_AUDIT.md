# AI_AUDIT

## 1. Unfair comparison with the baseline (Yanis)

Problem: the Random Forest used its best cutoff (0.125) while the baseline used the default 0.5, so the baseline looked much worse than it was.
Fix: I chose the best cutoff for the baseline on validation too (0.561).
Result: the baseline's F1 went from 0.136 to 0.182, close to the Random Forest's 0.202. That matches the fact that the AP gain isn't significant on the test set.

## 2. Too few epochs tested for the neural network (Yanis)

Problem: the AI only tried 20 and 60 epochs and concluded the MLP was clearly worse.
Fix: I tried 3, 5, 10, 20, 40 and 60 epochs with the same grouped cross-validation, and checked other random seeds.
Result: the best is 5 epochs (CV AP 0.145), as good as the tree models in cross-validation. It is still worse on validation, but the conclusion is now properly supported.

## 3. The initial evaluation opened the test set before threshold selection (Thibault Michel)

**Problem.** Codex initially evaluated the Random Forest on the test set at the default cutoff of 0.50 before the decision threshold had been selected. This exposed test results while the evaluation procedure was still being developed.

**Fix.** The revised experiment selected the cutoff by comparing F1 scores on the validation companies. It selected 0.15 and applied that fixed rule to the test companies. The guide records the earlier test run so readers can account for it.

**Result.** In the revised initial experiment, the Random Forest detected 170 of 970 failed company-year observations at 0.15. At 0.50, it detected zero. The test results served to measure the chosen rule and the earlier consultation remains a documented limitation. [Selection](../notebooks/03_model_comparison.ipynb) · [Evaluation](../notebooks/04_final_evaluation.ipynb) · [Project guide](../PROJECT.md)

## 4. Histogram Gradient Boosting used a row-level early-stopping split (Maël Tremblay)

**Problem.** The first Week 3 notebook left the default early stopping enabled for Histogram Gradient Boosting. Its internal split selected individual rows, allowing annual observations from one company to appear in both the fitting and stopping subsets.

**Fix.** The revised notebook sets early_stopping=False and tests fixed numbers of boosting iterations using the company-grouped folds.

**Result.** With the revised search, the best Histogram Gradient Boosting configuration used 100 iterations and reached an average precision of 0.147 in cross-validation and 0.179 on validation. [Week 3 notebook](../notebooks/05_week3_model_development.ipynb)
