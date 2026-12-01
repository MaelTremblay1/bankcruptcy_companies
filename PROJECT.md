# Corporate Bankruptcy Risk Classification

Can financial indicators distinguish observations from companies labelled `failed` from those labelled `alive`? This project uses annual financial statements from 8,971 US companies over 1999–2018. Each prediction refers to a single company-year row and its recorded label. [Dataset source on Kaggle](https://www.kaggle.com/datasets/utkarshx27/american-companies-bankruptcy-prediction-dataset)

## Run the project

Open this folder in VS Code with Python and Jupyter support. From the project folder in PowerShell, create the environment and install the pinned libraries. The notebooks were tested with Python 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Select `.venv` as the Python kernel. Open the notebooks in order and use **Run All** in each before moving on. The archive in `data/` can be read as-is. Notebook 02 saves the three prepared CSVs in `outputs/`. The following notebooks read those files and save the validation and test results in the same folder.

| Step | Notebook | What to check |
| --- | --- | --- |
| 1 | [Dataset exploration](notebooks/01_exploration.ipynb) | A row is one company-year. Only 6.63% of rows are labelled `failed`. |
| 2 | [Preparation and baselines](notebooks/02_preparation_and_baselines.ipynb) | Each company appears in one split. The dummy model's recall shows why accuracy is insufficient. |
| 3 | [Model comparison](notebooks/03_model_comparison.ipynb) | Compare models using validation average precision and choose a classification threshold using validation F1. |
| 4 | [Final evaluation](notebooks/04_final_evaluation.ipynb) | Check detected failures, missed failures, false alerts and the most influential features. |

## Method

- Split companies 60% / 20% / 20% with stratification on their recorded labels. The company and row proportions can differ because financial history lengths vary.
- Add return on assets, debt to assets and current ratio. Drop `X16` because it duplicates `X9`. Use the company identifier only for the split and keep the year for auditing.
- Compare the majority-class baseline and logistic regression with two tree ensembles. Select the model by validation average precision and its threshold by validation F1. Fit the selected configuration on the same training rows for final evaluation so the validation threshold applies to the same scoring rule.

The initial run also measured the default 0.50 cutoff on the test set. The threshold comparison was motivated by the zero recall at 0.50 on validation. The split and model selection stayed fixed, and the new cutoff was selected using validation F1.

## Results

Random Forest with maximum depth 8 had the highest validation average precision (0.194). The majority baseline scored 0.066 and the balanced logistic regression scored 0.143. The best validation F1 for the selected model came from a 0.15 cutoff.

On test, the Random Forest achieved 0.140 average precision and 0.692 ROC-AUC. At the chosen cutoff, it detected 170 of 970 failed observations (17.5% recall), with 715 false alerts (19.2% precision). The model identifies some useful financial patterns, but the number of misses and false alerts limits its practical value.

Market value, debt to assets and net income have the highest feature importance in the fitted forest.

## Course submission

Lab 5 also requests a final report, presentation, contribution matrix, prompt log and AI audit. The group should use its own contributions and verified observations when preparing those materials.
