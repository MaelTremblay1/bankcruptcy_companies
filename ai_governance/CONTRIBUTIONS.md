# CONTRIBUTIONS

We are three, so the pipeline is split into three modules, one per person.

## Data preparation and baselines — Thibault Michel

Files: `01_exploration.ipynb`, `02_preparation_and_baselines.ipynb`, `project_utils.py`

What I did myself: I based my implementation on code we had already developed in the labs, especially the scikit-learn scaling pipeline and logistic regression baseline. I supplied the dataset and project specification, set the scope of the initial implementation and reviewed how the split handled companies with multiple annual observations.

What the AI helped with: I estimate that Codex helped with about 30% of the code implementation for my module. It helped adapt the lab code to the bankruptcy dataset, draft and run the notebooks, and implement the company-level split, financial ratios and baseline evaluation.

## Model development (Week 3) — Maël Tremblay

Files: `03_model_comparison.ipynb`, `05_week3_model_development.ipynb`

What I did myself: I was responsible for the Week 3 notebook. I compared the candidate models with the Week 2 baselines, added an experiment on feature selection and revised the Histogram Gradient Boosting setup to respect the company-level validation protocol.

What the AI helped with: I used AI assistance while implementing the Week 3 notebook. I estimate that I did about 50% of the implementation work and that AI assistance accounted for the other 50%.

## Final evaluation and report (Week 4) — Yanis Messas

Files: `06_week4_final_evaluation.ipynb`, `report/`

What I did myself: I defined what Week 4 had to cover and kept the same company split as before. I froze the model and the cutoffs before opening the test set, set the rule for replacing the Random Forest, fixed the mistakes listed in AI_AUDIT and wrote the interpretation of the results.

What the AI helped with: Claude wrote about 40% of the notebook code and the first drafts of the explanations and the report. I reviewed everything, re-ran it and checked every number.