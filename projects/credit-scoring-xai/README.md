# Explainable Credit Scoring: ML, Deep Learning and XAI

Three-class classification of `Credit_Score`: `Poor`, `Standard`, and `Good`.

## Dataset
Paris Rohan, Kaggle — Credit Score Classification:  
https://www.kaggle.com/datasets/parisrohan/credit-score-classification

The original notebook schema matches the 100,000-row, 28-column benchmark. Download CSVs from Kaggle; they are not included here. Public reproductions describe this benchmark as synthetic/simulated. Treat it as a benchmark, not verified credit-bureau data or observed loan-default outcomes.

## Methods
- Classical ML: Logistic Regression, Decision Tree, Random Forest, Extra Trees.
- Boosting: XGBoost, LightGBM.
- Deep learning: PyTorch MLP baseline.
- Explainability: permutation importance, SHAP and LIME.
- Validation: customer-disjoint split and optional grouped CV.
- Metrics: accuracy, balanced accuracy, macro precision/recall/F1, weighted F1, one-vs-rest macro ROC-AUC and confusion matrix.

## Run
Open `notebooks/01_credit_scoring_ml_dl_xai.ipynb` in Colab/Jupyter, install dependencies, download the Kaggle CSVs and set the data path in the notebook.

No model scores are claimed yet because the source CSVs were not supplied for this publication. Do not use the predictions for real lending decisions.
