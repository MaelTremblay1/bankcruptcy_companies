# Prompt log — high-stakes interactions

Each entry is a real interaction with an AI assistant. Original prompts are quoted **verbatim**, in French, with an English translation. Later rephrasings are labelled. Each student writes their own entries (at least one per student, 4–6 in total; the group has three students).

| # | Owner | Module | Topic |
| --- | --- | --- | --- |
| Y1 | Yanis Messas | 3 | Fixing the protocol before writing the notebook |
| T1 | Thibault Michel | 1 | Using the project specification and labs to guide data preparation and baselines |
| M1 | Maël Tremblay | 2 | Company-grouped model selection and comparison with the Week 2 baseline |
| M2 | Maël Tremblay | 2 | Notebook revision: Week 2 baseline, robustness checks and feature selection |

---

## Y1 — Setting the rules before writing the Week 4 notebook (Yanis Messas)

**Tool and date.** Claude Code, 2026-12-09.

**Stake.** Notebook 06 trains new models and is the only notebook that uses the test set. One leak or a second use of the test set would invalidate the final results.

**Prompt**

"Explique moi la structure de base du code et les étapes importantes à réaliser. Je vais implémenter le code moi-même et je verrai avec toi en cas de difficultés. On garde le même split par entreprise. On doit vérifier par assert qu'on retrouve 46 642 / 16 261 lignes. Le test ne doit servir qu'une seule fois à la fin après avoir figé le modèle, le seuil et la règle de décision. N'invente pas de chiffres."

**Constraints and effect.** The prompt fixed the protocol before any code was written: same company split, checked with assert, and a single use of the test set after freezing the choices. As a result, the notebook checks the split row counts with assert, writes the final model, the cutoffs and the decision rule to a JSON file before loading the test set, and reads them back before the final evaluation. Every number in the report was checked against the notebook outputs.

---

## M1 — Company-grouped model selection (Maël Tremblay)

**Tool and date.** To confirm with Maël.

**Stake.** Week 3 compared the candidate models with the Week 2 baselines. Because the dataset contains several years per company, the validation protocol had to keep all observations from each company together.

**Prompt (rephrased in French)**

> Je dois faire la Week 3 : comparer plusieurs modèles avec les baselines de la Week 2. Le dataset a plusieurs années par entreprise, donc je veux une validation croisée à 5 folds groupés par entreprise sur le train, avec l'average precision comme métrique. Pour HistGradientBoosting, l'early stopping met de côté des lignes au hasard, donc il faut le désactiver et régler le nombre d'itérations. Le modèle final et son seuil doivent être choisis sur la validation, sans toucher au test.

**English translation of the rephrased prompt.**

*I need to do Week 3: compare several models with the Week 2 baselines. The dataset has several years per company, so I want 5-fold cross-validation grouped by company on the training set, with average precision as the metric. For HistGradientBoosting, early stopping holds out random rows, so it has to be disabled and the number of iterations tuned instead. The final model and its cutoff must be chosen on validation, without touching the test set.*

**Constraints and effect.** The hyperparameter search used five company-grouped folds on the training data. Histogram Gradient Boosting used a fixed number of iterations, with its built-in early stopping disabled. The final model and its cutoff were selected on the validation set: Random Forest (max depth 8) reached an average precision of 0.204, and the F1-maximising cutoff was 0.125. The implementation and results are in [notebook 05](https://github.com/MaelTremblay1/bankcruptcy_companies/blob/main/notebooks/05_week3_model_development.ipynb).

---

## M2 — Notebook revision (Maël Tremblay)

**Tool and date.** To confirm with Maël.

**Stake.** The new models had to be compared with the actual Week 2 baseline, and the feature selection could not see the companies used to score it.

**Prompt (rephrased in French)**

> Ajoute la régression logistique balanced de la Week 2 comme baseline de référence dans le tableau de validation, et vérifie que le gain n'est pas dû au hasard. Ajoute aussi une expérience de sélection de variables : les 20 variables contre 10 variables choisies à l'intérieur de chaque fold d'entraînement.

**English translation of the rephrased prompt.**

*Add the balanced logistic regression from Week 2 as the reference baseline in the validation table, and check that the gain is not due to chance. Also add a feature selection experiment: all 20 variables vs. 10 variables chosen inside each training fold.*

**Constraints and effect.** The revised version added the balanced logistic regression from Week 2 and a feature selection experiment comparing all 20 variables with 10 variables selected within each training fold. On validation, Random Forest scored 0.204 average precision and the Week 2 baseline scored 0.143. A company-level bootstrap gave a 95% interval of [0.029, 0.095] for the gain. The 10-variable model scored 0.199, so the 20 variables were kept. The implementation and results are in [notebook 05](https://github.com/MaelTremblay1/bankcruptcy_companies/blob/main/notebooks/05_week3_model_development.ipynb).

---

## T1 — Implementing the project from the course specification (Thibault Michel)

**Tool and date.** Codex, 2026-11-27.

**Stake.** The data preparation and baseline code set the protocol for later model comparisons. The supplied specification required the split to keep the annual observations of each company together.

**Prompt (rephrased in French)**

> Je dois mettre en œuvre les étapes de la Week 1 que j’ai listées à partir du Lab 5. Je t’envoie le dataset, le cahier des charges et les labs pour te donner le contexte. Je vais implémenter le code moi-même et t’envoyer ce que j’ai fait étape par étape pour que tu vérifies que ça correspond aux consignes ou que tu m’aides si j’en ai besoin.

**English translation of the rephrased prompt**

> I need to carry out the Week 1 steps I listed based on Lab 5. I'm sending you the dataset, the project specification and the labs for context. I'll implement the code myself and send you what I've done one step at a time so you can check it against the instructions or help me if I need it.

<details>
<summary>Original prompt and English translation</summary>

**Original prompt (verbatim)**

> Je dois implementer le projet spécifier dans le doc spécification, je t'envoies le dataset les spécifications et les étapes du projets qui sont listés dans le doc lab5, j'ai besoin de faire étapes par étapes le projet sans faire de truc trop "poussés" tu peux te baser sur les differents lab pour jauger le niveau que j'ai

**English translation**

> I need to implement the project described in the specification document. I'm sending you the dataset, the specifications and the project steps listed in the Lab 5 document. I need to do the project step by step without doing anything too advanced. You can use the different labs to gauge my level.

</details>

**Constraints and effect.** The prompt gave Codex the dataset, the specification and examples of the expected level. For Week 2, Codex implemented a 60/20/20 company-level split stratified by recorded status and evaluated the majority dummy and logistic regression baselines on validation. The balanced logistic regression achieved an average precision of 0.143. The split check confirmed that each company appeared in a single subset. The implementation and results are in [notebook 02](../notebooks/02_preparation_and_baselines.ipynb).