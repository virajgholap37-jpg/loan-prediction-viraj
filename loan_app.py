import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("loan_model_viraj.joblib")

st.title("🏦 Loan Approval Prediction System")
st.write("Model Accuracy: **83.74%**")

# ---- User Input Section ----

gender = st.selectbox("Gender", ["Male", "Female"])
married = st.selectbox("Married", ["Yes", "No"])
dependents = st.selectbox("Number of Dependents", [0, 1, 2, 3])
education = st.selectbox("Education", ["Graduate", "Not Graduate"])
self_emp = st.selectbox("Self Employed", ["Yes", "No"])
app_income = st.number_input("Applicant Income", min_value=0, max_value=100000, value=5000)
coapp_income = st.number_input("Co-applicant Income", min_value=0, max_value=100000, value=0)
loan_amount = st.number_input("Loan Amount", min_value=50, max_value=700, value=150)
loan_term = st.selectbox("Loan Term (Months)", [360, 180, 240, 120])
credit_history = st.selectbox("Credit History", [1, 0])
property_area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

# ---- Convert user input to numeric ----

gender = 1 if gender == "Male" else 0
married = 1 if married == "Yes" else 0
education = 1 if education == "Graduate" else 0
self_emp = 1 if self_emp == "Yes" else 0

property_area_map = {"Urban": 2, "Semiurban": 1, "Rural": 0}

# ---- Prepare data frame for prediction ----

input_data = pd.DataFrame({
    "Gender": [gender],
    "Married": [married],
    "Dependents": [dependents],
    "Education": [education],
    "Self_Employed": [self_emp],
    "ApplicantIncome": [app_income],
    "CoapplicantIncome": [coapp_income],
    "LoanAmount": [loan_amount],
    "Loan_Amount_Term": [loan_term],
    "Credit_History": [credit_history],
    "Property_Area": [property_area_map[property_area]]
})

# ---- Predict Loan Status ----

if st.button("Predict Loan Approval"):

    # ---- MANUAL RULE (strict override for project requirement) ----
    if (app_income <= 10000) and (loan_amount >= 5000):
        st.error("❌ Loan Not Approved (Income too low for this loan amount)")
    else:
        # ---- ML Model Prediction ----
        prediction = model.predict(input_data)[0]

        if prediction == 1:
            st.success("🎉 Loan Approved!")
        else:
            st.error("❌ Loan Not Approved")

