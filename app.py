import streamlit as st
import pandas as pd
import joblib

# Load the trained model
model = joblib.load("house_price_model.joblib")

# Page settings
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

# Title
st.title("🏠 House Price Prediction")
st.write("Enter the property details below to estimate its price.")

st.divider()

# -----------------------------
# INPUTS
# -----------------------------

col1, col2, col3 = st.columns(3)

with col1:
    square_footage = st.number_input(
        "Square Footage",
        min_value=450.0,
        max_value=8621.0,
        value=1800.0
    )

    bedrooms = st.number_input(
        "Bedrooms",
        min_value=1,
        max_value=6,
        value=3
    )

    bathrooms = st.number_input(
        "Bathrooms",
        min_value=1.0,
        max_value=6.0,
        value=2.5
    )

    year_built = st.number_input(
        "Year Built",
        min_value=1950,
        max_value=2024,
        value=2000
    )

    property_age = st.number_input(
        "Property Age",
        min_value=0,
        max_value=76,
        value=25
    )

with col2:
    lot_size = st.number_input(
        "Lot Size (SqFt)",
        min_value=1200.0,
        max_value=17847.0,
        value=6500.0
    )

    garage_spaces = st.number_input(
        "Garage Spaces",
        min_value=0.0,
        max_value=3.0,
        value=2.0
    )

    distance = st.number_input(
        "Distance to City Center (km)",
        min_value=0.5,
        max_value=99.6,
        value=8.0
    )

    crime_rate = st.number_input(
        "Crime Rate Index",
        min_value=0.2,
        max_value=32.9,
        value=2.5
    )

    school_rating = st.number_input(
        "School Rating",
        min_value=1.0,
        max_value=10.0,
        value=7.0
    )

with col3:
    income = st.number_input(
        "Average Area Income",
        min_value=25000.0,
        max_value=152968.0,
        value=75000.0
    )

    location = st.selectbox(
        "Location",
        ["Urban", "Suburban", "Rural"]
    )

    property_type = st.selectbox(
        "Property Type",
        ["Single Family", "Condo", "Townhouse"]
    )

    condition = st.selectbox(
        "Condition",
        ["Excellent", "Good", "Fair", "Poor"]
    )

    heating_type = st.selectbox(
        "Heating Type",
        ["Central", "Electric", "Gas", "None"]
    )

    has_pool = st.selectbox(
        "Has Pool?",
        [False, True]
    )

    is_renovated = st.selectbox(
        "Is Renovated?",
        [False, True]
    )

st.divider()

# -----------------------------
# PREDICTION
# -----------------------------

if st.button("🔮 Predict House Price", use_container_width=True):

    # Calculate the three engineered features
    total_rooms = bedrooms + bathrooms

    price_per_sqft = 0.0

    # New property = built within the last 5 years
    is_new_property = year_built >= 2020

    # Create input DataFrame
    input_data = pd.DataFrame({
        "Square_Footage": [square_footage],
        "Bedrooms": [bedrooms],
        "Bathrooms": [bathrooms],
        "Year_Built": [year_built],
        "Property_Age": [property_age],
        "Lot_Size_SqFt": [lot_size],
        "Garage_Spaces": [garage_spaces],
        "Distance_to_City_Center_km": [distance],
        "Crime_Rate_Index": [crime_rate],
        "School_Rating": [school_rating],
        "Avg_Area_Income": [income],
        "Location": [location],
        "Property_Type": [property_type],
        "Condition": [condition],
        "Heating_Type": [heating_type],
        "Has_Pool": [has_pool],
        "Is_Renovated": [is_renovated],
        "Price_per_SqFt": [price_per_sqft],
        "Total_Rooms": [total_rooms],
        "Is_New_Property": [is_new_property]
    })

    # Make prediction
    prediction = model.predict(input_data)

    # Display result
    st.success("Prediction completed!")

    st.metric(
        label="Estimated House Price",
        value=f"${prediction[0]:,.2f}"
    )