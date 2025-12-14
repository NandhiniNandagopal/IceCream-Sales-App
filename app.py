import streamlit as st
import pickle
import numpy as np

# Load model
with open('icecream_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("Ice Cream Sales Predictor 🍦")
st.write("Predict ice cream sales based on temperature")

# User input
temp = st.number_input("Temperature (°C)", min_value=0.0, max_value=60.0, value=30.0)

# Prediction
if st.button("Predict"):
    prediction = model.predict(np.array([[temp]]))
    st.success(f"Predicted Ice Cream Sales: {prediction[0]:.2f}")
