# ================================
# app.py (Life Insurance Approval Prediction System - Premium Background Updated)
# ================================

import streamlit as st
import pandas as pd
import joblib
import os

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(
    page_title="Life Insurance Approval Prediction System",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------
# Load Model
# -------------------------------
model_path = "model.pkl"

if not os.path.exists(model_path):
    st.error("❌ model.pkl file not found. Please place model.pkl in your project folder.")
    st.stop()

try:
    model = joblib.load(model_path)

except Exception as e:
    st.error(f"❌ Model Loading Error: {e}")
    st.info("Re-save your model using: joblib.dump(model, 'model.pkl')")
    st.stop()

# -------------------------------
# Custom CSS + HTML
# -------------------------------
st.markdown("""
<style>

/* -------------------------------
   Premium Animated Background
-------------------------------- */
.stApp {
    background: linear-gradient(-45deg,
        #0b1026,
        #1a1f4d,
        #3b1f70,
        #6d28d9,
        #2563eb,
        #0ea5e9
    );
    background-size: 500% 500%;
    animation: premiumGradient 18s ease infinite;
    color: white;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* Animated Gradient */
@keyframes premiumGradient {
    0% {background-position: 0% 50%;}
    25% {background-position: 50% 100%;}
    50% {background-position: 100% 50%;}
    75% {background-position: 50% 0%;}
    100% {background-position: 0% 50%;}
}

/* Floating Glow */
.stApp::before {
    content: "";
    position: fixed;
    top: -20%;
    left: -20%;
    width: 140%;
    height: 140%;
    background:
        radial-gradient(circle at 20% 20%, rgba(255,255,255,0.08), transparent 30%),
        radial-gradient(circle at 80% 30%, rgba(56,189,248,0.10), transparent 35%),
        radial-gradient(circle at 50% 80%, rgba(139,92,246,0.12), transparent 40%);
    animation: floatingGlow 20s linear infinite;
    z-index: -1;
}

@keyframes floatingGlow {
    0% {transform: rotate(0deg) scale(1);}
    50% {transform: rotate(180deg) scale(1.08);}
    100% {transform: rotate(360deg) scale(1);}
}

/* -------------------------------
   Title
-------------------------------- */
.main-title {
    text-align: center;
    font-size: 62px;
    font-weight: 900;
    color: white;
    margin-top: -20px;
    text-shadow: 0 0 40px rgba(255,255,255,0.35);
    animation: fadeDown 1.2s ease-in-out;
}

.sub-title {
    text-align: center;
    font-size: 22px;
    color: #dbeafe;
    margin-bottom: 35px;
    animation: fadeIn 2s ease-in-out;
}

/* -------------------------------
   Glass Form Card
-------------------------------- */
.form-container {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(20px);
    padding: 35px;
    border-radius: 25px;
    box-shadow: 0 8px 40px rgba(0,0,0,0.35);
    animation: slideUp 1.3s ease;
    transition: 0.4s;
    border: 1px solid rgba(255,255,255,0.12);
}

.form-container:hover {
    transform: translateY(-8px);
    box-shadow: 0 15px 55px rgba(255,255,255,0.12);
}

/* Labels */
label {
    color: white !important;
    font-size: 17px !important;
    font-weight: 700 !important;
}

/* -------------------------------
   Button
-------------------------------- */
div.stButton > button {
    width: 60%;
    display: block;
    margin: 30px auto;
    background: linear-gradient(90deg, #38bdf8, #8b5cf6);
    color: white;
    font-size: 24px;
    font-weight: bold;
    padding: 16px;
    border-radius: 16px;
    border: none;
    transition: all 0.4s ease-in-out;
    box-shadow: 0 0 22px rgba(56,189,248,0.45);
}

div.stButton > button:hover {
    transform: scale(1.06);
    background: linear-gradient(90deg, #ec4899, #8b5cf6);
    box-shadow: 0 0 30px rgba(236,72,153,0.5);
}

/* -------------------------------
   Result Card
-------------------------------- */
.result-box {
    text-align: center;
    padding: 35px;
    border-radius: 24px;
    margin-top: 30px;
    background: rgba(255,255,255,0.10);
    backdrop-filter: blur(18px);
    animation: zoomIn 0.8s ease-in-out;
    box-shadow: 0 0 35px rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.12);
}

.approved {
    color: #22c55e;
    font-size: 46px;
    font-weight: 900;
}

.rejected {
    color: #ff4b5c;
    font-size: 46px;
    font-weight: 900;
}

.metric {
    font-size: 22px;
    color: white;
    margin-top: 12px;
    font-weight: bold;
}

/* -------------------------------
   Animations
-------------------------------- */
@keyframes fadeDown {
    from {
        opacity: 0;
        transform: translateY(-50px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(70px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes zoomIn {
    from {
        opacity: 0;
        transform: scale(0.75);
    }
    to {
        opacity: 1;
        transform: scale(1);
    }
}

@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

</style>

<div class="main-title"> Life Insurance Approval Prediction System</div>
<div class="sub-title">AI-Powered Smart Approval using Health, Lifestyle & Risk Analysis</div>
""", unsafe_allow_html=True)

# -------------------------------
# User Input Form
# -------------------------------


col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 100, 25)
    sex = st.selectbox("Gender", ["Male", "Female"])
    bmi = st.slider("BMI", 10.0, 50.0, 22.0)
    children = st.slider("Number of Dependents", 0, 10, 0)

with col2:
    smoker = st.selectbox("Smoking Status", ["Yes", "No"])
    region = st.selectbox("Region", ["Southeast", "Southwest", "Northeast", "Northwest"])
    bmi_cat = st.selectbox("BMI Category", ["Underweight", "Normal", "Overweight", "Obese"])
    blood_pressure = st.selectbox("Blood Pressure", ["Low", "Normal", "High"])

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# Feature Engineering
# -------------------------------
sex_val = 1 if sex == "Male" else 0
smoker_val = 1 if smoker == "Yes" else 0
region_southeast = 1 if region == "Southeast" else 0
obese_smoker = 1 if (bmi_cat == "Obese" and smoker == "Yes") else 0

bmi_map = {
    "Underweight": 0,
    "Normal": 1,
    "Overweight": 2,
    "Obese": 3
}

bmi_cat_val = bmi_map[bmi_cat]

# -------------------------------
# Prediction Section
# -------------------------------
if st.button("🔍 Predict Approval Status"):

    input_data = pd.DataFrame([[
        obese_smoker,
        smoker_val,
        age,
        bmi,
        bmi_cat_val,
        region_southeast,
        children,
        sex_val
    ]], columns=[
        "obese_smoker",
        "smoker",
        "age",
        "bmi",
        "bmi_cat",
        "region_southeast",
        "children",
        "sex"
    ])

    try:
        predicted_value = float(model.predict(input_data)[0])

        risk_score = 0

        if age > 60:
            risk_score += 2
        elif age > 45:
            risk_score += 1

        if bmi > 35:
            risk_score += 2
        elif bmi > 28:
            risk_score += 1

        if smoker == "Yes":
            risk_score += 3

        if obese_smoker == 1:
            risk_score += 3

        if children > 4:
            risk_score += 1

        if risk_score <= 3:
            final_prediction = 1
            approval_percent = max(70, 100 - (risk_score * 10))
        else:
            final_prediction = 0
            approval_percent = max(20, 100 - (risk_score * 12))

        if final_prediction == 1:
            st.markdown(f"""
            <div class="result-box">
                <div class="approved">✅ APPROVED</div>
                <p>Your profile indicates acceptable life insurance eligibility.</p>
                <div class="metric">Approval Chance: {approval_percent:.2f}%</div>
                <div class="metric">Predicted Risk Value: {predicted_value:.2f}</div>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown(f"""
            <div class="result-box">
                <div class="rejected">❌ REJECTED</div>
                <p>Your profile currently indicates higher insurance risk.</p>
                <div class="metric">Approval Chance: {approval_percent:.2f}%</div>
                <div class="metric">Predicted Risk Value: {predicted_value:.2f}</div>
            </div>
            """, unsafe_allow_html=True)

    except Exception as pred_error:
        st.error(f"Prediction Error: {pred_error}")
