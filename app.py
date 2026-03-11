import streamlit as st
from src.prediction import HousePricePredictor

st.title("House Price Prediction")

st.write("Predict house prices using Machine Learning")

Area_sqft = st.number_input("Area in Square Feet")
Bedrooms = st.number_input("Number of Bedrooms")
Bathrooms = st.number_input("Number of Bathrooms")
Stories = st.number_input("Number of Stories")
Parking = st.number_input("Parking Spaces")
Age = st.number_input("House Age (Years)")
Location = st.number_input("Location Rating (1-5)")

if st.button("Predict Price"):

    model = HousePricePredictor()

    result = model.prediction(
        Area_sqft,
        Bedrooms,
        Bathrooms,
        Stories,
        Parking,
        Age,
        Location
    )

    st.success(f"Estimated House Price: {result[0]:.2f} Lakhs")