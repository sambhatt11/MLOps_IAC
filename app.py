import streamlit as st
import joblib
import numpy as np

st.title("Model API - Streamlit UI")

@st.cache_resource
def load_model():
    try:
        model = joblib.load("model.pkl")
        return model
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

model = load_model()

if model:
    st.success("Model loaded successfully!")

    # Example input fields
    feature1 = st.number_input("Customer ID", value=0.0)
    feature3 = st.number_input("Credit Score", value=0.0)
    feature4 = st.number_input("Geography", value=0.0)
    feature5 = st.number_input("Gender", value=0.0)
    feature6 = st.number_input("Age", value=0.0)
    feature7 = st.number_input("Tenure", value=0.0)
    feature8 = st.number_input("Balance", value=0.0)
    feature9 = st.number_input("Number of Products", value=0.0)
    feature10 = st.number_input("Has Credit Card", value=0.0)
    feature11 = st.number_input("Is Active Member", value=0.0)
    feature12 = st.number_input("Estimated Salary", value=0.0)

    if st.button("Predict"):
        X = np.array([[feature1, feature3, feature4, feature5, feature6, feature7, feature8, feature9, feature10, feature11, feature12]])
        pred = model.predict(X)
        st.write(f"Prediction: {pred[0]}")
else:
    st.warning("No model loaded — please check model.pkl")
