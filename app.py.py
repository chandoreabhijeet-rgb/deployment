import streamlit as st
import pickle
import numpy as np

# --------------------------
# Load Model and Scaler
# --------------------------
with open("model (4).pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler (4).pkl", "rb") as f:
    scaler = pickle.load(f)

# --------------------------
# App Title
# --------------------------
st.title("💧 Water Quality Prediction App")
st.write("Enter the water parameters below to check if water is potable (safe to drink).")

# --------------------------
# User Input
# --------------------------
ph = st.number_input("pH", min_value=0.0, max_value=14.0, value=7.0)
hardness = st.number_input("Hardness (mg/L)", value=100.0)
solids = st.number_input("Solids (ppm)", value=500.0)
chloramines = st.number_input("Chloramines (mg/L)", value=7.0)
sulfate = st.number_input("Sulfate (mg/L)", value=300.0)
conductivity = st.number_input("Conductivity (µS/cm)", value=400.0)
organic_carbon = st.number_input("Organic Carbon (mg/L)", value=10.0)
trihalomethanes = st.number_input("Trihalomethanes (µg/L)", value=80.0)
turbidity = st.number_input("Turbidity (NTU)", value=3.0)

# --------------------------
# Prediction
# --------------------------
if st.button("Predict"):
    # Prepare input
    input_data = np.array([[ph, hardness, solids, chloramines, sulfate, conductivity, organic_carbon, trihalomethanes, turbidity]])
    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)

    # Show result
    if prediction[0] == 1:
        st.success("✅ Water is Potable (Safe to drink)")
    else:
        st.error("❌ Water is Not Potable (Unsafe to drink)")

# --------------------------
# Footer
# --------------------------
st.markdown("---")
st.markdown("Project by Abhijeet Chandore | Water Quality Prediction")