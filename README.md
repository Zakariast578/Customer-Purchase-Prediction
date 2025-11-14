# Hami MiniMarket – Customer Purchase Prediction

## Overview

This project implements an end‑to‑end **customer purchase prediction** system for Hami MiniMarket using the UCI Online Retail dataset. It includes data preprocessing, feature engineering, model training (Random Forest and Logistic Regression), and an interactive Streamlit app for comparing predictions.

## Project Structure

- `app.py` – Streamlit app for interactive predictions.
- `Customer Purchase Prediction.ipynb` – Notebook with EDA, feature engineering, and model training.
- `models/` – Trained models saved with `joblib`.
- `dataset/` – Source data and any processed files (not included here if large).
- `screenshots/` – UI and results screenshots.
- `reflection_paper.md` – Developer reflection on the project.
- `requirements.txt` – Python dependencies.

## Demo Screenshots

Below are some example visualizations from the training and evaluation phase (stored in `screenshots/`):

- Random Forest ROC/metrics plot  
    ![Random Forest ROC curve and metrics](screenshots/RF.png)

- Random Forest confusion matrix  
    ![Random Forest confusion matrix](screenshots/RF-Matrix.png)

- Logistic Regression confusion matrix  
    ![Logistic Regression confusion matrix](screenshots/LR-Matrx.png)

- Web app prediction view  
    ![Web app prediction interface](screenshots/Web.png)

- Not-buy prediction example  
    ![Example of a Not-Buy prediction](screenshots/Not-Buy.png)


## Installation

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows Git Bash
# or on cmd/PowerShell
# venv\\Scripts\\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Streamlit App

From the project root (`Week-4` folder), run:

```bash
streamlit run app.py
```

Then open the URL printed in the terminal (usually `http://localhost:8501`).

## How to Use the App

1. Open the sidebar and choose your preferred language (English or Somali).
2. Enter customer features:
     - Total transactions
     - Total quantity purchased
     - Total spent (£)
     - Average unit price (£)
     - Unique products count
     - Days since last purchase
3. Click **Predict**.
4. Review the predictions and probabilities from **Random Forest** and **Logistic Regression**, plus the comparison table.

## Models

- **Random Forest**:
    - High performance, captures complex patterns.
    - Saved as `models/hami_rf_model.joblib`.
- **Logistic Regression**:
    - Interpretable baseline with strong performance.
    - Saved as `models/hami_lr_model.joblib`.

## Reflection and Learning

For a detailed discussion of the workflow, model evaluation, and personal reflection, see `reflection_paper.md`.

## Credits

- Dataset: UCI Online Retail dataset.
- Developed as part of the HamiSkills Internship (Week 4).
