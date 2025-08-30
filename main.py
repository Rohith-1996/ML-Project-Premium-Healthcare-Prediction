import streamlit as st
import pandas as pd
from prediction_helper import predict

st.title('Health Insurance Prediction App')

categorical_options = {
    'Gender': ['Male', 'Female'],
    'Region': ['Northeast', 'Northwest', 'Southeast', 'Southwest'],
    'Marital_status': ['Unmarried', 'Married'],
    'Bmi_category': ['Overweight', 'Underweight', 'Normal', 'Obesity'],
    'Smoking_status': ['Regular', 'Occasional', 'No Smoking'],
    'Employment_status': ['Self-Employed', 'Freelancer', 'Salaried'],
    'Medical_history': ['High blood pressure', 'No Disease', 'Diabetes & High blood pressure',
                        'Diabetes & Heart disease', 'Diabetes', 'Diabetes & Thyroid',
                        'Heart disease', 'Thyroid', 'High blood pressure & Heart disease'],
    'Insurance_plan': ['Silver', 'Bronze', 'Gold']
}

row1 = st.columns(3)
row2 = st.columns(3)
row3 = st.columns(3)
row4 = st.columns(3)

with row1[0]:
    age = st.number_input('Age', min_value=18, max_value=100, step=1)
with row1[1]:
    number_of_dependants = st.number_input('Number of dependents', min_value = 1, max_value = 20, step = 1)
with row1[2]:
    income_lakhs = st.number_input('Income Lakhs', min_value = 1, max_value = 50, step = 1)

with row2[0]:
    genetical_risk = st.number_input('Genetical Risk', min_value = 1, max_value = 5, step = 1)
with row2[1]:
    insurance_plan = st.selectbox('Insurance Plan', categorical_options['Insurance_plan'])
with row2[2]:
    employment_status = st.selectbox('Employment status', categorical_options['Employment_status'])

with row3[0]:
    gender = st.selectbox('Gender', categorical_options['Gender'])
with row3[1]:
    marital_status = st.selectbox('Marital status', categorical_options['Marital_status'])
with row3[2]:
    bmi_category = st.selectbox('Bmi Category', categorical_options['Bmi_category'])

with row4[0]:
    region = st.selectbox('Region', categorical_options['Region'])
with row4[1]:
    smoking_status = st.selectbox('Smoking Status', categorical_options['Smoking_status'])
with row4[2]:
    medical_history = st.selectbox('Medical History', categorical_options['Medical_history'])

input_dict = {
    'Age' : age,
    'Number of Dependents' : number_of_dependants,
    'Income in Lakhs' : income_lakhs,
    'Genetical Risk' : genetical_risk,
    'Insurance Plan' : insurance_plan,
    'Employment Status' : employment_status,
    'Gender' : gender,
    'Martial Status' : marital_status,
    'BMI Category' : bmi_category,
    'Region' : region,
    'Smoking Status' : smoking_status,
    'Medical History' : medical_history
}

if st.button('Predict'):
    prediction = predict(input_dict)
    st.success(f'Predicted Premium : {prediction}')