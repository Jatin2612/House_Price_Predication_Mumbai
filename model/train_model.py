import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle
import os

# Load dataset
df = pd.read_csv('../data/mumbai_house_prices.csv')

# Prepare features and target
X = df[['Area (sqft)', 'Bedrooms', 'Bathrooms', 'Location']]
y = df['Price (Lakh ₹)']

# One-hot encode Location
X = pd.get_dummies(X, columns=['Location'])

# Train-test split (not strictly needed for demo, but good practice)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model training
model = LinearRegression()
model.fit(X_train, y_train)

# Save model and columns
os.makedirs('./', exist_ok=True)
with open('house_price_model.pkl', 'wb') as f:
    pickle.dump((model, list(X.columns)), f)

print("Model trained and saved as house_price_model.pkl")