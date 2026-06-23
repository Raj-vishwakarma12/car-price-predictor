import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load Model
model = pickle.load(open("car_price_model.pkl", "rb"))

# Page Config
st.set_page_config(
    page_title="Car Price Predictor",
    page_icon="🚗",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.big-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #1f4e79;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: gray;
    margin-bottom: 30px;
}

.prediction-box {
    background: linear-gradient(90deg, #4CAF50, #2E8B57);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    color: white;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="big-title">🚗 Car Price Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Predict Resale Car Price using Machine Learning</div>',
    unsafe_allow_html=True
)

# Sidebar
st.sidebar.title("Project Information")

st.sidebar.success("Model : XGBoost Regressor")
st.sidebar.info("Accuracy : 94.88%")

st.sidebar.write("""
### Features

✔ Present Price

✔ Driven Kms

✔ Owner

✔ Car Age

✔ Fuel Type

✔ Seller Type

✔ Transmission
""")

# Input Section
col1, col2 = st.columns(2)

with col1:
    present_price = st.number_input(
        "Present Price (Lakhs)",
        min_value=0.0,
        value=5.0
    )

    driven_kms = st.number_input(
        "Driven Kilometers",
        min_value=0,
        value=30000
    )

    owner = st.selectbox(
        "Owner",
        [0, 1, 2, 3]
    )

    car_age = st.number_input(
        "Car Age (Years)",
        min_value=0,
        value=5
    )

with col2:

    fuel = st.selectbox(
        "Fuel Type",
        ["Petrol", "Diesel"]
    )

    seller = st.selectbox(
        "Seller Type",
        ["Dealer", "Individual"]
    )

    transmission = st.selectbox(
        "Transmission",
        ["Manual", "Automatic"]
    )

# Encoding

fuel_diesel = 1 if fuel == "Diesel" else 0
fuel_petrol = 1 if fuel == "Petrol" else 0

seller_individual = 1 if seller == "Individual" else 0

transmission_manual = 1 if transmission == "Manual" else 0

# Prediction Button

if st.button("🚀 Predict Price"):

    input_data = pd.DataFrame({
        'Present_Price': [present_price],
        'Driven_kms': [driven_kms],
        'Owner': [owner],
        'Car_Age': [car_age],
        'Fuel_Type_Diesel': [fuel_diesel],
        'Fuel_Type_Petrol': [fuel_petrol],
        'Selling_type_Individual': [seller_individual],
        'Transmission_Manual': [transmission_manual]
    })

    pred_log = model.predict(input_data)

    # Reverse Log Transformation
    pred_price = np.expm1(pred_log)

    st.markdown(
        f"""
        <div class="prediction-box">
            💰 Estimated Selling Price <br><br>
            ₹ {pred_price[0]:.2f} Lakh
        </div>
        """,
        unsafe_allow_html=True
    )

    st.balloons()

# Footer
st.markdown("---")

st.markdown(
    """
    <center>
    Developed by <b>Raj Vishwakarma</b> 🚀
    <br>
    Car Price Prediction using XGBoost
    </center>
    """,
    unsafe_allow_html=True
)