import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression

# Sample dataset
data = {
    "Area": [1000, 1500, 2000, 2500, 3000],
    "Bedrooms": [2, 3, 3, 4, 4],
    "Price": [300000, 450000, 500000, 600000, 650000]
}

df = pd.DataFrame(data)

# Train model
X = df[["Area", "Bedrooms"]]
y = df["Price"]

model = LinearRegression()
model.fit(X, y)

# Streamlit UI
st.title("🏠 House Price Predictor")

area = st.slider("Area (sq ft)", 500, 5000, 2000)
bedrooms = st.slider("Bedrooms", 1, 5, 3)

if st.button("Predict Price"):
    prediction = model.predict([[area, bedrooms]])
    st.success(f"Estimated Price: ₹{int(prediction[0])}")