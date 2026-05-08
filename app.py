import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load('xgb_churn_model.pkl')
model_columns = joblib.load('model_columns.pkl')

st.title("Customer Churn Prediction")

# User Inputs
tenure = st.number_input("Tenure", 0, 100)
monthlycharges = st.number_input("Monthly Charges", 0.0, 1000.0)
totalcharges = st.number_input("Total Charges", 0.0, 100000.0)

gender = st.selectbox("Gender", ["Male", "Female"])
contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])

# Create input dataframe
input_dict = {
    'tenure': tenure,
    'MonthlyCharges': monthlycharges,
    'TotalCharges': totalcharges
}

# Convert categorical values
if gender == "Male":
    input_dict['gender_Male'] = 1
else:
    input_dict['gender_Male'] = 0

# Contract
input_dict['Contract_One year'] = 1 if contract == "One year" else 0
input_dict['Contract_Two year'] = 1 if contract == "Two year" else 0

# Internet Service
input_dict['InternetService_Fiber optic'] = 1 if internet == "Fiber optic" else 0
input_dict['InternetService_No'] = 1 if internet == "No" else 0

# Fill remaining columns
for col in model_columns:
    if col not in input_dict:
        input_dict[col] = 0

# Arrange columns
input_df = pd.DataFrame([input_dict])
input_df = input_df[model_columns]

# Prediction
if st.button("Predict"):
    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.error("Customer Will Churn")
    else:
        st.success("Customer Will Stay")