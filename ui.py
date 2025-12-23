import streamlit as st
import pandas as pd
import pickle


model = pickle.load(open('rf_model.pkl', 'rb'))


feature_columns = model.feature_names_in_


st.set_page_config(
    page_title="Heart Disease Predictor",
    page_icon="❤️",
    layout="wide"
)


st.markdown(
    """
    <h1 style='text-align: center; color: crimson;'>❤️ Heart Disease Prediction App</h1>
    <p style='text-align: center; font-size:16px;'>An intelligent assistant will guide you through the inputs!</p>
    """,
    unsafe_allow_html=True
)

st.write("---")


st.info("💡 Hi! I'm your health assistant. I'll guide you through a few questions to predict your heart disease risk.")


with st.expander("Step 1: Basic Information"):
    age = st.number_input("Age", 1, 120, 50, help="Enter your age in years")
    sex = st.selectbox("Sex", ["M", "F"], help="Select your biological sex")

with st.expander("Step 2: Chest Pain and Blood Info"):
    cp = st.selectbox("Chest Pain Type", ["typical angina", "atypical angina", "non-anginal", "asymptomatic"], help="Type of chest pain experienced")
    trestbps = st.number_input("Resting Blood Pressure (mmHg)", 50, 250, 120)
    chol = st.number_input("Serum Cholesterol (mg/dl)", 100, 600, 200)
    fbs = st.selectbox("Fasting Blood Sugar > 120 mg/dl", ["True", "False"], help="Indicates if fasting blood sugar is high")

with st.expander("Step 3: ECG and Heart Rate"):
    restecg = st.selectbox("Resting ECG", ["normal", "ST-T abnormality", "left ventricular hypertrophy"])
    thalch = st.number_input("Max Heart Rate Achieved", 50, 250, 150)
    exang = st.selectbox("Exercise Induced Angina", ["True", "False"])
    oldpeak = st.number_input("ST depression induced by exercise", 0.0, 10.0, 1.0)
    slope = st.selectbox("Slope of ST segment", ["upsloping", "flat", "downsloping"])

st.write("---")


if st.button("Predict ❤️"):

    
    input_dict = {
        'age': age,
        'trestbps': trestbps,
        'chol': chol,
        'thalch': thalch,
        'oldpeak': oldpeak,
        'sex_M': 1 if sex=='M' else 0,
        'cp_typical angina': 1 if cp=='typical angina' else 0,
        'cp_atypical angina': 1 if cp=='atypical angina' else 0,
        'cp_non-anginal': 1 if cp=='non-anginal' else 0,
        'cp_asymptomatic': 1 if cp=='asymptomatic' else 0,
        'fbs_True': 1 if fbs=='True' else 0,
        'restecg_normal': 1 if restecg=='normal' else 0,
        'restecg_ST-T abnormality': 1 if restecg=='ST-T abnormality' else 0,
        'restecg_left ventricular hypertrophy': 1 if restecg=='left ventricular hypertrophy' else 0,
        'exang_True': 1 if exang=='True' else 0,
        'slope_upsloping': 1 if slope=='upsloping' else 0,
        'slope_flat': 1 if slope=='flat' else 0,
        'slope_downsloping': 1 if slope=='downsloping' else 0
    }

    input_data = pd.DataFrame([input_dict])

    
    input_data = input_data.reindex(columns=feature_columns, fill_value=0)

    
    prediction = model.predict(input_data)[0]

    
    st.write("---")
    if prediction == 1:
        st.markdown(
            "<h2 style='color:red; text-align:center;'>⚠️ High Risk of Heart Disease!</h2>",
            unsafe_allow_html=True
        )
        st.warning("You should consult a doctor for further evaluation. Stay healthy! ❤️")
    else:
        st.markdown(
            "<h2 style='color:green; text-align:center;'>💚 Low Risk of Heart Disease</h2>",
            unsafe_allow_html=True
        )
        st.success("Great! Keep following a healthy lifestyle. 🏃‍♂️🥗")

        st.balloons()
