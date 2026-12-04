# Prédiction de faillite d'entreprise par Machine Learning

> Projet de Machine Learning — ESILV, A4 S1
> 🚧 **Statut : en cours**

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
- [Équipe et modules](#équipe-et-modules)
- [Feuille de route](#feuille-de-route)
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

| Dataset | Source | Contenu | Intérêt |
|---|---|---|---|
| **Polish Companies Bankruptcy** *(choix recommandé)* | [UCI](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data) | ~43 000 observations, 64 ratios financiers, 5 fichiers selon l'horizon (1 à 5 ans) | Beaucoup de valeurs manquantes et d'outliers, ce qui donne de la matière pour le prétraitement |
| Taiwanese Bankruptcy Prediction *(alternative)* | [UCI](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction) / Kaggle | ~6 800 entreprises, 95 ratios, ~3 % de faillites | Plus propre et plus petit |

Les deux datasets sont publics et **fortement déséquilibrés**. Les chiffres exacts sont à vérifier au chargement des données.

---

## Méthodologie

### Exploration et prétraitement

Les traitements sont **choisis** pendant l'EDA, puis **exécutés dans un Pipeline**, jamais sur le dataset entier.

- **Qualité des données :** types, doublons, valeurs impossibles (dénominateur nul, infinis).
- **Valeurs manquantes :** taux par variable, analyse MCAR / MAR / MNAR, indicatrices « manquant » si le fait d'être manquant est lié à la faillite, imputation justifiée (médiane, KNN, itérative).
- **Outliers :** winsorisation (percentiles 1–99), transformation log ou Yeo-Johnson, `RobustScaler`. Pas de suppression à l'aveugle, car une entreprise extrême est souvent celle qui fait faillite.
- **Déséquilibre :** `class_weight`, SMOTE, undersampling, appliqués **sur le train uniquement**.
- **Tests statistiques :** normalité (Shapiro, Kolmogorov-Smirnov), puis comparaison des classes par **Mann-Whitney** (les ratios ne sont pas normaux).
- **Colinéarité :** corrélations de Spearman, VIF, sélection de variables ou ACP.

### Protocole anti-leakage

```mermaid
flowchart LR
    A[Données brutes] --> B{Split stratifié 80/20<br/>seed fixe}
    B -->|Train| C[StratifiedKFold<br/>5 plis]
    B -->|Test intouché| G[Évaluation finale<br/>IC bootstrap 95 %]
    C --> D[Pipeline imblearn<br/>imputation → scaling → SMOTE<br/>→ sélection → modèle]
    D --> E[Comparaison des modèles<br/>et réglage des hyperparamètres]
    E --> F[Choix du seuil<br/>sur la validation]
    F --> G
```

1. **Split d'abord**, tout le reste ensuite. Le jeu de test n'est utilisé qu'à l'évaluation finale.
2. **Validation croisée stratifiée** (5 plis) sur le train pour comparer les modèles et régler les hyperparamètres.
3. **Tout dans un `imblearn.pipeline.Pipeline`** : chaque pli ne voit que ses propres données d'entraînement.
4. **Risque temporel :** si une même entreprise apparaît sur plusieurs années, un split aléatoire fuit. On le discute et, si possible, on teste un split par année ou par entreprise (`GroupKFold`).
5. **Seuil de décision** choisi sur la validation selon le coût métier des faux négatifs, jamais sur le test.

---

## Modèles

| Version | Contenu |
|---|---|
| **Baselines** | `DummyClassifier` (montre que l'accuracy trompe), régression logistique `class_weight='balanced'` avec calibration |
| **Référence financière** | Altman Z-score (1968) |
| **AutoML v0.1** | Imputation, encodage, scaling ; sélection automatique de variables ; arbre de décision, régression logistique, SVM, KNN, random forest ; optimisation par GridSearch, RandomizedSearch ou Optuna (score : PR-AUC) |
| **v0.2+** | Gradient boosting (XGBoost, LightGBM, CatBoost), random forest réglé, SVM à noyau |
| **Ensembles** | Voting ou stacking avec méta-modèle entraîné sur des prédictions *out-of-fold* |
| **Algorithme hors cours** | Justifié par un article scientifique. Pistes : MLP ou TabNet, Balanced Random Forest ou EasyEnsemble, Isolation Forest |

Chaque nouvelle version part des limites de la précédente et se compare à la baseline **avec le même protocole**.

---

## Évaluation

- **Métrique principale :** PR-AUC
- **Métriques complémentaires :** ROC-AUC, recall, F1 / F2 sur la classe faillite, MCC, matrice de confusion
- **Jamais l'accuracy seule :** prédire « jamais de faillite » donne environ 95 % d'accuracy.
- **Incertitude :** intervalles de confiance par bootstrap sur le test, écart-type entre les plis
- **Significativité des écarts :** test de McNemar ou comparaison des IC bootstrap
- **Sur- et sous-apprentissage :** scores train vs validation, courbes d'apprentissage
- **Interprétabilité :** importance des variables, **SHAP**, lien avec la finance (rentabilité, endettement, liquidité)
- **Robustesse :** analyse des faillites ratées, test de changement de distribution (entraîner sur un horizon, tester sur un autre)

---

## Structure du dépôt

```
.
├── README.md
├── requirements.txt          # versions figées (pip freeze)
├── notebooks/                # ou src/ : code découpé par module
├── report/
│   └── Report_Group_XX.pdf   # rapport en anglais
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

Les données sont à télécharger depuis la page UCI indiquée dans [Données](#données).

Principes suivis pour que les résultats soient reproductibles à l'identique :

- versions des librairies figées dans `requirements.txt` ;
- seeds fixées partout (`random_state`, NumPy, SMOTE, découpages de CV) ;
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

## Équipe et modules

| Module | Contenu | Responsable |
|---|---|---|
| **M1 : Données et EDA** | Chargement, qualité, statistiques, visualisations | *À définir* |
| **M2 : Prétraitement et features** | Imputation, outliers, scaling, déséquilibre, sélection de variables | *À définir* |
| **M3 : Modélisation** | Baseline, AutoML, modèles avancés, ensembles, algorithme hors cours | *À définir* |
| **M4 : Évaluation et interprétation** | Protocole de validation, métriques, IC, tests statistiques, SHAP | *À définir* |

---

## Feuille de route

- [ ] Business case et formalisation du problème
- [ ] Choix du dataset, source citée
- [ ] Attribution des 4 modules dans `CONTRIBUTIONS.md`
- [ ] EDA : manquants, outliers, déséquilibre, corrélations, tests statistiques
- [ ] Split train/test avant tout prétraitement
- [ ] Prétraitement complet (y compris SMOTE) dans un Pipeline
- [ ] Métriques adaptées au déséquilibre
- [ ] Baseline, Altman Z-score et benchmarks de la littérature
- [ ] AutoML v0.1 avec protocole, risques et plan
- [ ] v0.2+ : modèles avancés, ensemble, algorithme hors cours
- [ ] Intervalles de confiance et tests de significativité
- [ ] `PROMPT_LOG.md` et `AI_AUDIT.md` complétés
- [ ] Rapport en anglais, références vérifiées
- [ ] `requirements.txt` figé, seeds, chemins relatifs, test sur environnement vierge

---

## Références

- Altman, E. I. (1968). *Financial ratios, discriminant analysis and the prediction of corporate bankruptcy.* The Journal of Finance, 23(4), 589–609.
- Zięba, M., Tomczak, S. K., & Tomczak, J. M. (2016). *Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction.* Expert Systems with Applications, 58, 93–101.
- Liang, D., Lu, C.-C., Tsai, C.-F., & Shih, G.-A. (2016). *Financial ratios and corporate governance indicators in bankruptcy prediction: A comprehensive study.* European Journal of Operational Research, 252(2), 561–572.
