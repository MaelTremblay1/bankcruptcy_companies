# Prédiction de faillite d'entreprise par Machine Learning

> Projet de Machine Learning — ESILV, A4 S1

Prédire, à partir des **ratios financiers** d'une entreprise, si elle fera faillite. Le projet met l'accent sur un pipeline **rigoureux et sans fuite de données**, des **métriques adaptées au déséquilibre des classes**, et un usage **documenté et audité** de l'IA générative.

---

## Implémentation actuelle

Les notebooks utilisent le [dataset américain de faillite d'entreprise](https://www.kaggle.com/datasets/utkarshx27/american-companies-bankruptcy-prediction-dataset). Ils classent le statut historique des entreprises et utilisent un découpage 60/20/20 par entreprise.

[Guide d'exécution et résultats](PROJECT.md) | [Notebooks](notebooks/)

Les sections ci-dessous présentent le cadrage initial du projet.

---

## Sommaire

- [Business case](#business-case)
- [Données](#données)
- [Méthodologie](#méthodologie)
- [Modèles](#modèles)
- [Évaluation](#évaluation)
- [Structure du dépôt](#structure-du-dépôt)
- [Installation et reproductibilité](#installation-et-reproductibilité)
- [Gouvernance de l'IA](#gouvernance-de-lia)
- [Références](#références)

---

## Business case

| | |
|---|---|
| **Utilisateurs** | Banques, investisseurs, auditeurs |
| **Décision appuyée** | Accorder un crédit, provisionner un risque |
| **Lien avec l'ingénierie financière** | Risque de crédit, Altman Z-score, cadre de Bâle |

**Formalisation :** classification binaire, faillite (`1`) ou non (`0`) à un horizon donné.

**Coût des erreurs :** rater une faillite (*faux négatif*) coûte beaucoup plus cher qu'une fausse alerte (*faux positif*). Le seuil de décision et les métriques en tiennent compte.

---

## Données

Dataset américain de faillite d'entreprise ([Kaggle](https://www.kaggle.com/datasets/utkarshx27/american-companies-bankruptcy-prediction-dataset)) : 78 682 lignes (une par entreprise et par année), 8 971 entreprises cotées entre 1999 et 2018, 18 variables comptables. Seulement 6,6 % des lignes sont en faillite. Le fichier est fourni dans `data/`.

---

## Méthodologie

- **Qualité :** pas de valeurs manquantes ni de doublons ; X16 est une copie de X9 et a été retirée ; 3 ratios ajoutés (rentabilité, endettement, liquidité).
- **Outliers :** gardés, car ce sont de vraies entreprises ; mise à l'échelle dans un Pipeline pour la régression logistique et le MLP.
- **Déséquilibre :** average precision comme métrique principale, pas de SMOTE.
- **Tests statistiques :** Mann-Whitney avec correction de Holm, sur une valeur par entreprise.
- **Colinéarité :** corrélations de Spearman.

### Protocole anti-leakage

1. Découpage **par entreprise** : 60 % train, 20 % validation, 20 % test.
2. Réglage des modèles par validation croisée à 5 plis **groupée par entreprise** (`StratifiedGroupKFold`).
3. Toute transformation dans un `Pipeline`, ajusté sur le train seulement.
4. Early stopping désactivé, car il mélange les années d'une même entreprise.
5. Modèle et seuil choisis sur la validation, puis figés ; le test n'est utilisé qu'une fois.

---

## Modèles

| Étape | Modèles |
|---|---|
| Baselines (week 2) | Dummy, régression logistique `class_weight='balanced'` |
| Week 3 | Random Forest, Gradient Boosting, Hist Gradient Boosting |
| Week 4 | Ensembles (moyenne, rangs, stacking), MLP (algorithme hors cours) |

**Modèle final :** Random Forest (100 arbres, profondeur 8).

---

## Évaluation

- **Métrique principale :** average precision (PR-AUC)
- **Métriques complémentaires :** ROC-AUC, précision, recall, F1, Brier score
- **Incertitude :** intervalles de confiance par bootstrap sur les entreprises
- **Analyse :** recall selon l'année, test de dérive dans le temps, importance par permutation

**Résultat sur le test :** average precision de 0,142 (hasard : 0,062) et ROC-AUC de 0,690.

---

## Structure du dépôt

```
.
├── README.md
├── requirements.txt          # versions figées
├── data/                     # dataset
├── notebooks/                # notebooks 01 à 06
├── report/
│   └── Report_Michel_Tremblay_Messas.pdf
└── ai_governance/
    ├── CONTRIBUTIONS.md
    ├── PROMPT_LOG.md
    └── AI_AUDIT.md
```

---

## Installation et reproductibilité

```bash
git clone <url-du-depot>
cd <nom-du-depot>

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

Les données sont déjà fournies dans `data/`. Lancer les notebooks 01 à 06 dans l'ordre.

Principes suivis pour que les résultats soient reproductibles à l'identique :

- versions des librairies figées dans `requirements.txt` ;
- seeds fixées partout (`random_state`, NumPy, découpages de CV) ;
- chemins relatifs uniquement ;
- notebooks exécutables de haut en bas sans erreur ;
- projet testé dans un environnement virtuel neuf.

---

## Gouvernance de l'IA

L'usage de l'IA générative est documenté au fil du projet dans le dossier [`ai_governance/`](ai_governance/) :

| Fichier | Contenu |
|---|---|
| [`PROMPT_LOG.md`](ai_governance/PROMPT_LOG.md) | 4 à 6 interactions clés : prompt « nu » vs prompt contraint (schéma des données, frontières anti-leakage, hypothèses statistiques, procédure de repli), ce qui a été gardé ou rejeté |
| [`AI_AUDIT.md`](ai_governance/AI_AUDIT.md) | Au moins 4 erreurs réelles de l'IA : code fautif, cause racine, correction, preuve (score avant/après) |
| [`CONTRIBUTIONS.md`](ai_governance/CONTRIBUTIONS.md) | Tableau module × étudiant : ce qui a été conçu par l'étudiant et ce qui a été généré par l'IA |

---

## Références

- Altman, E. I. (1968). *Financial ratios, discriminant analysis and the prediction of corporate bankruptcy.* The Journal of Finance, 23(4), 589–609.
- Lombardo, G. et al. (2022). *Machine Learning for Bankruptcy Prediction in the American Stock Market: Dataset and Benchmarks.* Future Internet, 14(8), 244.
- Barboza, F., Kimura, H., & Altman, E. (2017). *Machine learning models and bankruptcy prediction.* Expert Systems with Applications, 83, 405–417.
