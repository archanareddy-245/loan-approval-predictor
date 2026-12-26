import streamlit as st
import pandas as pd
import joblib
st.set_page_config(page_title="Loan Approval Predictor", layout="centered")
st.title("Loan Approval Predictor")
st.write("Enter applicant details below to predict loan approval probability.")
model = joblib.load("model.pkl")
income = st.number_input("Monthly Applicant Income ($)", min_value=1000, max_value=50000, value=5000, step=500)
loan_amount = st.number_input("Loan Amount Requested ($ in thousands)", min_value=10, max_value=1000, value=150, step=10)
credit_score = st.slider("Credit Score", min_value=300, max_value=850, value=700)
employed = st.selectbox("Employment Status", ["Employed", "Self-Employed / Unemployed"])
employed_val = 1 if employed == "Employed" else 0
if st.button("Predict Loan Approval"):
    input_df = pd.DataFrame([[income, loan_amount, credit_score, employed_val]],
                            columns=["ApplicantIncome", "LoanAmount", "CreditScore", "Employed"]) 
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1] * 100
    if prediction == 1:
        st.success(f"Approved! (Approval Confidence: {probability:.1f}%)")
    else:
        st.error(f"Not Approved (Approval Confidence: {probability:.1f}%)")