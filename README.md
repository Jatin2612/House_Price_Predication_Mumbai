# 🏠 Mumbai House Price Predictor

This project demonstrates a machine learning approach for predicting housing prices in Mumbai using a sample dataset, a trained ML model, and an interactive web-based UI.

---

## Features

- **Data Generation:** Script to generate a realistic sample dataset of Mumbai house prices.
- **Model Training:** Trains a Linear Regression model using scikit-learn and saves it for future use.
- **Interactive UI:** Predict house prices instantly using a modern Streamlit web app.
- **Customizable:** Add more data, tune model, or enhance UI as per your needs!

---

## Project Structure

```
mumbai_house_price_pred/
├── data/
│   └── mumbai_house_prices.csv         # Generated dataset (~1000 rows)
├── model/
│   ├── train_model.py                  # Model training script
│   └── house_price_model.pkl           # Trained & pickled ML model
├── gui/
│   ├── app_streamlit.py                # Streamlit UI for prediction
│   └── generate_data.py                # Data generation script
└── README.md                           # This file
```

---

## Setup Instructions

### 1. Clone or Download This Repository

### 2. Install Dependencies

Make sure you have Python 3.8+.

```bash
pip install pandas numpy scikit-learn streamlit
```

### 3. Generate the Dataset (if not already present)

```bash
cd gui
python generate_data.py
cd ..
```
- This creates `data/mumbai_house_prices.csv`

### 4. Train the Model

```bash
cd model
python train_model.py
cd ..
```
- This creates `model/house_price_model.pkl`

### 5. Launch the Interactive Web App

```bash
cd gui
streamlit run app_streamlit.py
```
- The app will open in your browser.

---

## How It Works

- **Data**: Predicts Mumbai house prices based on area, bedrooms, bathrooms, and location.
- **Model**: Linear Regression trained with scikit-learn.
- **UI**: Streamlit web app for easy, interactive predictions.

---

## Customization Ideas

- Add more features (like building age, amenities, etc.)
- Use advanced models (Random Forest, XGBoost, etc.)
- Connect with real-world datasets for better accuracy.
- Enhance UI: add charts, show feature importances, etc.

---

## License

This project is for learning and demonstration purposes. Feel free to modify and extend!

---

**Created with ❤️ by Jatin Mishra**
