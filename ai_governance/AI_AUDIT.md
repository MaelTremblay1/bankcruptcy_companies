# AI_AUDIT

## 1. Stacking score was too optimistic (Yanis)

Problem: in the first AI version, the stacking meta-model was trained and scored on the same rows, so its cross-validation score was too good.
Fix: I trained the meta-model on four folds and scored it on the fifth, for each fold.
Result: the score went from 0.147 to 0.145. Stacking still doesn't beat the Random Forest, so the final choice didn't change.

## 2. Unfair comparison with the baseline (Yanis)

Problem: the Random Forest used its best cutoff (0.125) while the baseline used the default 0.5, so the baseline looked much worse than it was.
Fix: I chose the best cutoff for the baseline on validation too (0.561).
Result: the baseline's F1 went from 0.136 to 0.182, close to the Random Forest's 0.202. That matches the fact that the AP gain isn't significant on the test set.

## 3. Too few epochs tested for the neural network (Yanis)

Problem: the AI only tried 20 and 60 epochs and concluded the MLP was clearly worse.
Fix: I tried 3, 5, 10, 20, 40 and 60 epochs with the same grouped cross-validation, and checked other random seeds.
Result: the best is 5 epochs (CV AP 0.145), as good as the tree models in cross-validation. It is still worse on validation, but the conclusion is now properly supported.

## 4. Drift test mixed two effects (Yanis)

Problem: the AI compared a model trained before 2008 with one trained on all years, but the first one also had half the data. So we couldn't tell if the drop came from the period or from having less data.
Fix: I added a model trained on a random sample of the same size, taken from all years.
Result: the same-size model scores 0.240, almost like the full model (0.243), while the pre-2008 model scores 0.123. The drop really comes from the period.

## 5. TODO(Thibault)

Problem / fix / result.

## 6. TODO(Maël)

Problem / fix / result. (Possible example: Hist Gradient Boosting's built-in early stopping, which mixes rows of the same company, disabled in notebook 05. Only if it really came from an AI suggestion.)