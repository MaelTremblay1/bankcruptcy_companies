# Prompt log — high-stakes interactions

Each entry is a real interaction with an AI assistant. Original prompts are quoted **verbatim**, in French, with an English translation. Later rephrasings are labelled. Each student writes their own entries (at least one per student, 4–6 in total; the group has three students).

| # | Owner | Module | Topic |
| --- | --- | --- | --- |
| Y1 | Yanis Messas | 3 | Fixing the protocol before writing the notebook |
| M1 | Maël Tremblay | 2 | Company-grouped model selection and comparison with the Week 2 baseline |
| T1 | Thibault Michel | 1 | Using the project specification and labs to guide data preparation and baselines |

---

## Y1 — Setting the rules before writing the Week 4 notebook (Yanis Messas)

**Tool and date.** Claude Code

**Stake.** Notebook 06 trains new models and is the only notebook that uses the test set. One leak or a second use of the test set would invalidate the final results.

**Prompt**
"Explique moi la structure de base du code et les étapes importantes à réaliser. Je vais implémenter le code moi-même et je verrai avec toi en cas de difficultés. On garde le même split par entreprise. On doit vérifier par assert qu'on retrouve 46 642 / 16 261 lignes. Le test ne doit servir qu'une seule fois à la fin après avoir figé le modèle, le seuil et la règle de décision. N'invente pas de chiffres."

**Constraints and effect.** The prompt fixed the protocol before any code was written: same company split, checked with assert, and a single use of the test set after freezing the choices. As a result, the notebook checks the split row counts with assert, writes the final model, the cutoffs and the decision rule to a JSON file before loading the test set, and reads them back before the final evaluation. Every number in the report was checked against the notebook outputs.

---

## M1 — Company-grouped model selection in Week 3 (Maël Tremblay)

**Tool and date.** To confirm with Maël.

**Stake.** Week 3 compared the candidate models with the Week 2 baselines. Because the dataset contains several years per company, the validation protocol had to keep all observations from each company together.

**Original prompt (verbatim) and English translation.** Pending Maël's original message.

**Constraints verified in the notebook.** The hyperparameter search used five company-grouped folds on the training data. The final model and its cutoff were selected on the validation set. Histogram Gradient Boosting used a fixed number of iterations, with its built-in early stopping disabled.

**Changes visible in the notebook.** The revised version added the balanced logistic regression from Week 2 and a feature selection experiment comparing all 20 variables with 10 variables selected within each training fold. On validation, Random Forest scored 0.204 average precision and the Week 2 baseline scored 0.143. [Week 3 notebook](../notebooks/05_week3_model_development.ipynb)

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
