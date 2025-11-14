# Reflection – Hami MiniMarket Customer Purchase Prediction (Week 4)

## 1. Project Overview

In Week 4 I built an end‑to‑end **customer purchase prediction system** for Hami MiniMarket using the UCI Online Retail dataset. The main objective was to predict whether an existing customer is likely to make a purchase in the near future and to expose the model through a simple Streamlit web app.

This reflection summarizes the data preparation, feature engineering, model training, evaluation, deployment, and key learnings from a developer/ML engineer perspective.

---

## 2. Data Understanding and Preprocessing

**Dataset:** UCI Online Retail (≈ 540k transaction records).

### 2.1 Data Cleaning

- Removed rows with missing customer IDs and other critical fields.
- Filtered out invalid records such as negative quantities and prices.
- Converted dates to proper datetime types to calculate recency features.

### 2.2 Customer‑Level Feature Engineering

Transactions were aggregated at the **customer level** to create features that describe overall behavior:

- `total_transactions` – number of invoices per customer.
- `total_quantity` – total units purchased.
- `total_spent` – total monetary value (quantity × unit price).
- `avg_unit_price` – average price per unit.
- `n_unique_products` – count of distinct products purchased.
- `days_since_last_purchase` – recency feature based on the last invoice date.

### 2.3 Target Definition

I defined a binary target variable:

- `1` → customer made a repeat purchase.
- `0` → no repeat purchase within the defined time window.

This framing turns the problem into a **binary classification** task suitable for common ML models such as Logistic Regression and Random Forest.

---

## 3. Modeling Approach

I trained and compared two models with scikit‑learn:

1. **RandomForestClassifier** – non‑linear, tree‑based ensemble.
2. **LogisticRegression** – linear, interpretable baseline.

### 3.1 Random Forest

- Achieved **100% accuracy** on the held‑out test split.
- Showed very high precision and recall.
- Feature importance analysis highlighted `days_since_last_purchase` as the strongest predictor, followed by spending and quantity features.

While the metrics look perfect, this also indicates a **high risk of overfitting**, so in a production scenario I would add cross‑validation, regularization and, ideally, validation on a completely unseen time‑based split.

### 3.2 Logistic Regression

- Accuracy around **96.9%**.
- Precision around **92.4%**.
- Very strong recall for repeat buyers.
- Lightweight model that is fast to train and easy to explain to non‑technical stakeholders.

### 3.3 Why Compare These Two Models?

- **Logistic Regression** provides a transparent baseline and clear coefficients for understanding how each feature affects purchase probability.
- **Random Forest** captures non‑linear relationships and complex interactions between features.

The comparison illustrates the classic trade‑off between **interpretability** and **raw predictive performance**.

---

## 4. Model Evaluation

To evaluate the models, I used standard classification metrics:

- Accuracy.
- Precision, Recall, and F1‑score.
- Confusion Matrix to understand types of errors.
- ROC Curve / AUC to assess ranking quality.
- Feature importance (for Random Forest).

### 4.1 Key Insights

- Random Forest achieved perfect scores on the test set, which is impressive but suspicious – a sign that I should be careful about data leakage or overfitting.
- Logistic Regression delivered slightly lower accuracy but more realistic generalization performance and easier interpretation.

From a developer point of view, I would treat Logistic Regression as a **reliable baseline** and use Random Forest as a **strong but carefully validated** production candidate.

---

## 5. Streamlit Application and Deployment

To make the solution interactive and practical, I built a Streamlit app (`app.py`):

- Loads the trained models from `models/hami_rf_model.joblib` and `models/hami_lr_model.joblib`.
- Exposes a sidebar form where the user inputs customer features:
  - total transactions
  - total quantity
  - total spent
  - average unit price
  - number of unique products
  - days since last purchase
- Runs predictions with both Random Forest and Logistic Regression.
- Displays predicted class and probability for each model.
- Presents a small comparison table so users can see how the models differ.

The app also includes a **Somali/English language toggle**, which improves usability for Somali‑speaking users and demonstrates how ML tools can be localized.

This deployment step turned the notebook work into a usable **ML micro‑service style** interface for business stakeholders.

---

## 6. Bilingual Documentation

Throughout the notebook and app, I mixed **Somali and English explanations**. This was intentional for two reasons:

- Make the project accessible to Somali learners and stakeholders.
- Practice writing documentation that is inclusive and localized while still being technically accurate.

From a developer perspective, this also shows how UI text and documentation can be made configurable without affecting the core model logic.

---

## 7. Professional Outputs

By the end of the week, I produced several deliverables:

- A clean Jupyter Notebook documenting the full workflow (EDA → features → models → evaluation).
- Serialized models with **joblib** stored in the `models/` directory.
- A working Streamlit app for real‑time prediction and model comparison.
- A project structure that is ready for a GitHub repository and portfolio use.
- Material that can be turned into a LinkedIn post, including charts and concise explanations of the business value.

---

## 8. Personal Reflection and Learnings

This project helped me grow as an aspiring ML engineer in several areas:

### 8.1 End‑to‑End ML Pipeline Thinking

I practiced the full lifecycle: **data cleaning → feature engineering → model training → evaluation → deployment**. This reinforced how each step depends on the previous one and how small data issues can propagate into model performance.

### 8.2 Understanding Customer Behavior

Aggregating data at the **customer level** changed how I think about retail analytics. Instead of focusing on individual transactions, I started to see patterns such as frequency, recency, and monetary value, which are critical for churn and retention models.

### 8.3 Interpreting and Trusting Models

Comparing Random Forest and Logistic Regression taught me to:

- Use simple models as a sanity check.
- Treat very high scores with caution and investigate possible leakage or overfitting.
- Communicate trade‑offs between interpretability and performance to non‑technical audiences.

---

## 9. Conclusion

Overall, the Hami MiniMarket customer purchase prediction project strengthened my practical machine learning skills and gave me a more realistic view of how models support business decisions. The combination of a well‑structured dataset, clear evaluation metrics, and a deployed Streamlit app reflects a real‑world predictive analytics workflow.

This experience is an important step in my journey toward becoming a stronger ML engineer and building production‑ready, value‑driven data products.

---

HamiSkills Internship
