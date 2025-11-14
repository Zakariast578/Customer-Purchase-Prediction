import streamlit as st
import pandas as pd
import joblib

# ==========================================
# LANGUAGE TOGGLE
# ==========================================
lang = st.sidebar.selectbox("Language / Luqadda", ["English", "Somali"])

def txt(en, so):
    return en if lang == "English" else so

# ==========================================
# PAGE TITLE
# ==========================================
st.title(txt(
    "🛒 Hami MiniMarket — Customer Purchase Prediction",
    "🛒 Hami MiniMarket — Saadaasha Iibka Macmiilka"
))

st.write(txt(
    "This app predicts whether a customer is likely to make a purchase next month.",
    "App-kan wuxuu kuu sheegayaa suurta galnimada macmiilka inuu wax iibsado bisha soo socota."
))

st.write(txt(
    "Compare predictions using Random Forest and Logistic Regression models.",
    "Is barbar dhig saadaasha Random Forest iyo Logistic Regression."
))

# ==========================================
# LOAD MODELS
# ==========================================
rf_model = joblib.load("models/hami_rf_model.joblib")
lr_model = joblib.load("models/hami_lr_model.joblib")

# ==========================================
# SIDEBAR INPUT FORM
# ==========================================
st.sidebar.header(txt("Customer Features", "Astaamaha Macmiilka"))

total_transactions = st.sidebar.number_input(txt("Total Transactions", "Tirada Dhammaan Macaamilada"), min_value=0, value=5)
total_quantity = st.sidebar.number_input(txt("Total Quantity Purchased", "Wadarta Qadarka La Iibsaday"), min_value=0, value=10)
total_spent = st.sidebar.number_input(txt("Total Spent (£)", "Wadarta Lacagta La Bixiyay (£)"), min_value=0.0, value=200.0)
avg_unit_price = st.sidebar.number_input(txt("Average Unit Price (£)", "Celceliska Qiimaha U-baahinta (£)"), min_value=0.0, value=20.0)
n_unique_products = st.sidebar.number_input(txt("Unique Products Count", "Tirada Alaabaha Kala Duwan"), min_value=1, value=5)
days_since_last_purchase = st.sidebar.number_input(txt("Days Since Last Purchase", "Maalmihii U Dambeeyay ee Iibsiga"), min_value=0, value=30)

# Prepare DataFrame
input_df = pd.DataFrame([{
    "total_transactions": total_transactions,
    "total_quantity": total_quantity,
    "total_spent": total_spent,
    "avg_unit_price": avg_unit_price,
    "n_unique_products": n_unique_products,
    "days_since_last_purchase": days_since_last_purchase
}])

# ==========================================
# PREDICTION BUTTON
# ==========================================
if st.button(txt("Predict", "Saadaali")):

    # Random Forest
    rf_pred = rf_model.predict(input_df)[0]
    rf_prob = rf_model.predict_proba(input_df)[0][1]

    # Logistic Regression
    lr_pred = lr_model.predict(input_df)[0]
    lr_prob = lr_model.predict_proba(input_df)[0][1]

    st.subheader(txt("🔍 Prediction Results", "🔍 Natiijooyinka Saadaasha"))

    # Results in columns
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🌳 Random Forest")
        st.write(f"**{txt('Prediction:', 'Saadaal:')}** {'Will Buy ✅' if rf_pred==1 else 'Will NOT Buy ❌'}")
        st.progress(float(rf_prob))
        st.write(f"**Probability:** {rf_prob:.2%}")

    with col2:
        st.markdown("### 📈 Logistic Regression")
        st.write(f"**{txt('Prediction:', 'Saadaal:')}** {'Will Buy ✅' if lr_pred==1 else 'Will NOT Buy ❌'}")
        st.progress(float(lr_prob))
        st.write(f"**Probability:** {lr_prob:.2%}")

    # Comparison Table
    st.markdown("### 📊 " + txt("Model Comparison", "Isbarbardhigga Moodooyinka"))
    results = pd.DataFrame({
        txt("Model", "Moodel"): ["Random Forest", "Logistic Regression"],
        txt("Prediction", "Saadaal"): [
            "Will Buy" if rf_pred==1 else "Will NOT Buy",
            "Will Buy" if lr_pred==1 else "Will NOT Buy"
        ],
        txt("Probability", "Fursad"): [rf_prob, lr_prob]
    })
    st.table(results)

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.markdown(txt(
    "💡 Adjust the values in the sidebar to see how predictions change.",
    "💡 Ka beddel qiimayaasha sidebar-ka si aad u aragto sida saadaashu isu beddesho."
))

st.markdown(txt(
    "🔹 Random Forest handles complex patterns better.",
    "🔹 Random Forest wuxuu si fiican u fahmaa xogaha adag."
))
st.markdown(txt(
    "🔹 Logistic Regression is simpler and easier to interpret.",
    "🔹 Logistic Regression waa mid fudud oo la fahmi karo."
))
