import streamlit as st
import pandas as pd
import pickle
import os

# Path to the trained model
MODEL_PATH = '../model/house_price_model.pkl'

# Load model and columns
@st.cache_resource
def load_model():
    if not os.path.exists(MODEL_PATH):
        st.error("Trained model not found. Please run train_model.py first.")
        st.stop()
    with open(MODEL_PATH, 'rb') as f:
        model, columns = pickle.load(f)
    locations = [col.replace('Location_', '') for col in columns if col.startswith('Location_')]
    return model, columns, locations

model, columns, locations = load_model()

# App title
st.title("🏠 Mumbai House Price Predictor")

with st.form("prediction_form"):
    st.subheader("Enter House Details")
    area = st.slider("Area (sqft)", 400, 2000, 900, step=10)
    bedrooms = st.selectbox("Bedrooms", [1, 2, 3, 4], index=1)
    bathrooms = st.selectbox("Bathrooms", [1, 2, 3], index=1)
    location = st.selectbox("Location", locations)
    submit = st.form_submit_button("Predict Price")

if submit:
    # Prepare input for prediction
    input_dict = {
        'Area (sqft)': [area],
        'Bedrooms': [bedrooms],
        'Bathrooms': [bathrooms],
    }
    for loc_col in [col for col in columns if col.startswith('Location_')]:
        input_dict[loc_col] = [1 if loc_col == f'Location_{location}' else 0]
    X_new = pd.DataFrame(input_dict)
    X_new = X_new.reindex(columns=columns, fill_value=0)
    price = model.predict(X_new)[0]
    st.success(f"💰 **Predicted Price:** ₹{price:.2f} Lakh")

st.markdown("---")
st.caption("Built with Streamlit • Mumbai House Price ML Demo")