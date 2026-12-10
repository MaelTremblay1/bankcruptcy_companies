# Prompt log — high-stakes interactions

Each entry is a real interaction with an AI assistant. Original prompts are quoted **verbatim**, in French, with an English translation. Later rephrasings are labelled. Each student writes their own entries (at least one per student, 4–6 in total; the group has three students).

| # | Owner | Module | Topic |
| --- | --- | --- | --- |
| Y1 | Yanis Messas | 3 | Constraining the Week 4 work: data schema, anti-leakage rules, statistical assumptions, checks |
| Y2 | Yanis Messas | 3 | From a bare request ("do the notebook") to a constrained one (consistency with notebooks 01–05) |
| M1 | Maël Tremblay | 2 | Company-grouped model selection and comparison with the Week 2 baseline |
| T1 | Thibault Michel | 1 | Using the project specification and labs to guide data preparation and baselines |

---

## Y1 — Constraining the Week 4 work before any code (Yanis Messas)

**Tool:** Claude Code (Claude Opus 5.5), 2026-12-09. **Stake:** notebook 06 trains new models and is the only notebook that evaluates on the test set, so one leak or a second use of the test set would invalidate the final results.

**Prompt (excerpts, verbatim).** The opening message described the project, the dataset (78,682 company-years, 8,971 companies, X1–X18, X16 = X9, 6.63% failed rows, 20 features), the split of Weeks 2–3 and the Week 3 results. It then gave these rules:

> 1. On garde **le même split par entreprise** (même seed). Vérifier par `assert` qu'on retrouve 46 642 / 16 261 lignes.
> 2. Tout réglage se fait par **CV groupée sur le train**, toute sélection sur la **validation**. **Le test ne sert qu'une seule fois, à la fin**, après avoir figé le modèle, le seuil et la règle de décision (par exemple dans `outputs/week4_frozen_choices.json`).
> 3. Toute transformation (scaler, quantile transform, sélection de features) va dans un **Pipeline**, ajusté sur le pli d'entraînement seulement. Pas de SMOTE.
> 4. **Pas d'early stopping interne** (HGB, MLP) : il tient à l'écart des *lignes* au hasard, donc des lignes d'une même entreprise se retrouvent des deux côtés.
> 5. Les intervalles de confiance se font par **bootstrap sur les entreprises**, pas sur les lignes.
> 6. Les tests statistiques se font sur **une valeur par entreprise** (lignes non indépendantes). Mann-Whitney plutôt que t-test (ratios non normaux), correction de Holm.
> 7. Métrique principale : **average precision** (le hasard vaut environ le taux de positifs, 0,066). Jamais l'accuracy seule.

> Ne jamais inventer de chiffres, de références ou de prompts. Vérifier chaque chiffre du rapport contre les sorties du notebook.
> Me signaler toute fuite de données possible.

It also gave the numbers of an earlier draft, with the instruction: *« si mes chiffres s'écartent beaucoup de ceux-ci, il faut comprendre pourquoi »*.

*Translation.* (1) Keep the same company split and seed, checked by `assert`. (2) Tune only by grouped CV on train and select on validation; use the test set once, at the end, after freezing the model, the threshold and the decision rule in a JSON file. (3) Every transformation inside a Pipeline fitted on the training fold only; no SMOTE. (4) No internal early stopping, because it holds out random rows, so rows of one company end up on both sides. (5) Confidence intervals by bootstrapping companies, not rows. (6) Statistical tests on one value per company, Mann–Whitney rather than t-test (non-normal ratios), Holm correction. (7) Main metric: average precision, never accuracy alone. Never invent numbers, references or prompts; check every number of the report against the notebook outputs; report any possible leakage. If my numbers differ a lot from the earlier draft, find out why.

**What each constraint guards against.**

| Constraint | Type | Risk it removes |
| --- | --- | --- |
| Row counts 46,642 / 16,261 checked by `assert` | Data schema / fallback test | A silently different split, which would make the Week 3 comparison meaningless |
| Test used once, after freezing to a JSON file | Leakage boundary | Choosing the model or the threshold on test (optimistic final score) |
| Transformations inside a `Pipeline`, no SMOTE | Leakage boundary | Quantiles or scaling learned on held-out companies; synthetic rows mixing companies |
| No internal early stopping | Leakage boundary | Rows of the same company on both sides of the stopping split |
| Bootstrap on companies, one value per company in tests | Statistical assumption | Treating correlated company-years as independent, so p-values and intervals that are too small |
| Mann–Whitney + Holm | Statistical assumption | Normality assumption on skewed ratios; false positives over 20 tests |
| Reference numbers from an earlier draft | Fallback test | Unexplained differences going unnoticed |

**Effect on the AI output (notebook 06).** The notebook checks the split with `assert`, including the reproduction of the Week 3 AP within 0.001. The test rows are only built in section 7, after `outputs/week4_frozen_choices.json` is written, and section 7 reads the choices back from disk. Stacking is trained on out-of-fold scores. The MLP's number of epochs is tuned by grouped CV with `early_stopping=False`. Every interval is a company-level bootstrap. The Mann–Whitney tests use one median per training company with a Holm correction. The final test numbers match the earlier draft (for example, test AP 0.142).

---

## Y2 — From a bare request to a constrained one (Yanis Messas)

**Tool:** Claude Code (Claude Opus 5.5), 2026-12-09. **Stake:** notebook 06 is graded with the other notebooks and has to be defended at the oral exam. A notebook that does not look like the rest of the project, or has no saved results, is harder to read and to defend.

**Bare prompt (verbatim):**

> fais le notebook et après on fera les 3 fichiers

*Translation:* "Do the notebook and then we'll do the 3 files."

**What the AI produced.** The methodology followed the constraints of Y1, but the AI used its own style: long explanatory paragraphs, a custom matplotlib theme and palette, no saved outputs and no final conclusions section, unlike notebooks 01–05 (AI_AUDIT entry Y1).

**Constrained prompts that followed (verbatim):**

> fais la même redaction que les autres, faut que ça soit identique viusellement

> mais c'est pas terminé!!!!!! base toi sur la facon de rediger des autres notebook par pitié

*Translation:* "Write it the same way as the others, it has to look identical." / "But it's not finished!!! Base it on the way the other notebooks are written, please."

**Effect.** The AI first read the structure of notebooks 01–05 (titles, markdown, colours, figure sizes, saved outputs), then aligned notebook 06 on notebook 05:

- the **Task.** / **Scope.** introduction and a numbered "Experimental methodology" section;
- **Question:** / **Protocol.** paragraphs and "Model | Role | Configuration" tables;
- "Failure mode N — …" subsections, modelled on "Error analysis N — …";
- the default matplotlib style with `#43749B` bars and `#BC664C` dashed reference lines;
- outputs saved by running the notebook in a Jupyter kernel;
- a final "Analysis of results and conclusions" section built like section 8 of notebook 05.

**Lesson.** A bare request leaves the form to the AI. The constraint that worked pointed to an existing reference in the project (notebook 05) rather than describing the style in words.

---

## M1 — Company-grouped model selection (Maël Tremblay)

**Tool and date.** To confirm with Maël.

**Stake.** Week 3 compared the candidate models with the Week 2 baselines. Because the dataset contains several years per company, the validation protocol had to keep all observations from each company together.

**Prompt (rephrased in French).**

> Je dois faire la Week 3 : comparer plusieurs modèles avec les baselines de la Week 2. Le dataset a plusieurs années par entreprise, donc je veux une validation croisée à 5 folds groupés par entreprise sur le train, avec l'average precision comme métrique. Pour HistGradientBoosting, l'early stopping met de côté des lignes au hasard, donc il faut le désactiver et régler le nombre d'itérations. Le modèle final et son seuil doivent être choisis sur la validation, sans toucher au test.

**English translation of the rephrased prompt.**

*I need to do Week 3: compare several models with the Week 2 baselines. The dataset has several years per company, so I want 5-fold cross-validation grouped by company on the training set, with average precision as the metric. For HistGradientBoosting, early stopping holds out random rows, so it has to be disabled and the number of iterations tuned instead. The final model and its cutoff must be chosen on validation, without touching the test set.*

**Original prompt (verbatim).**

> Pending Maël's original message.

**English translation.**

*Pending Maël's original message.*

**Constraints and effect.** The hyperparameter search used five company-grouped folds on the training data. Histogram Gradient Boosting used a fixed number of iterations, with its built-in early stopping disabled. The final model and its cutoff were selected on the validation set: Random Forest (max depth 8) reached an average precision of 0.204, and the F1-maximising cutoff was 0.125. The implementation and results are in [notebook 05](https://github.com/MaelTremblay1/bankcruptcy_companies/blob/main/notebooks/05_week3_model_development.ipynb).

---

## M2 — Notebook revision (Maël Tremblay)

**Tool and date.** To confirm with Maël.

**Stake.** The new models had to be compared with the actual Week 2 baseline, and the feature selection could not see the companies used to score it.

**Prompt (rephrased in French).**

> Ajoute la régression logistique balanced de la Week 2 comme baseline de référence dans le tableau de validation, et vérifie que le gain n'est pas dû au hasard. Ajoute aussi une expérience de sélection de variables : les 20 variables contre 10 variables choisies à l'intérieur de chaque fold d'entraînement.

**English translation of the rephrased prompt.**

*Add the balanced logistic regression from Week 2 as the reference baseline in the validation table, and check that the gain is not due to chance. Also add a feature selection experiment: all 20 variables vs. 10 variables chosen inside each training fold.*

**Original prompt (verbatim).**

> Pending Maël's original message.

**English translation.**

*Pending Maël's original message.*

**Constraints and effect.** The revised version added the balanced logistic regression from Week 2 and a feature selection experiment comparing all 20 variables with 10 variables selected within each training fold. On validation, Random Forest scored 0.204 average precision and the Week 2 baseline scored 0.143. A company-level bootstrap gave a 95% interval of [0.029, 0.095] for the gain. The 10-variable model scored 0.199, so the 20 variables were kept. The implementation and results are in [notebook 05](https://github.com/MaelTremblay1/bankcruptcy_companies/blob/main/notebooks/05_week3_model_development.ipynb).
