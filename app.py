import streamlit as st
import mysql.connector
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from datetime import timedelta

st.title("🌦️ Basic Weather Prediction Dashboard")

# -------------------------------
# MySQL Connection
# -------------------------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="shiva",
    database="weather_project"
)

query = "SELECT * FROM weather_data"
data = pd.read_sql(query, conn)

# -------------------------------
# Data Processing
# -------------------------------
data['date'] = pd.to_datetime(data['date'])

# Force numeric conversion (important)
data['temperature'] = pd.to_numeric(data['temperature'], errors='coerce')
data['humidity'] = pd.to_numeric(data['humidity'], errors='coerce')
data['rainfall'] = pd.to_numeric(data['rainfall'], errors='coerce')
data['wind_speed'] = pd.to_numeric(data['wind_speed'], errors='coerce')

data.dropna(inplace=True)

data['year'] = data['date'].dt.year
data['month'] = data['date'].dt.month

st.subheader("📊 Data Preview")
st.write(data.head())

# -------------------------------
# Rainfall Trend
# -------------------------------
st.subheader("🌧️ Yearly Rainfall Trend")

yearly_rain = data.groupby('year')['rainfall'].sum()

fig1, ax1 = plt.subplots()
ax1.bar(yearly_rain.index, yearly_rain.values)
ax1.set_title("Yearly Rainfall")
st.pyplot(fig1)

# -------------------------------
# Hottest Month
# -------------------------------
monthly_avg_temp = data.groupby('month')['temperature'].mean()
hottest_month = monthly_avg_temp.idxmax()

st.subheader("🔥 Hottest Month")
st.success(f"Hottest Month: {hottest_month}")

# -------------------------------
# Highest Rainfall Year
# -------------------------------
highest_rain_year = yearly_rain.idxmax()

st.subheader("🌧️ Highest Rainfall Year")
st.success(f"Highest Rainfall Year: {highest_rain_year}")

# -------------------------------
# Machine Learning Models
# -------------------------------
X = data[['humidity', 'wind_speed', 'rainfall']]
y = data['temperature']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Linear Regression
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
lr_score = lr_model.score(X_test, y_test)

# Random Forest
rf_model = RandomForestRegressor(random_state=42)
rf_model.fit(X_train, y_train)
rf_score = rf_model.score(X_test, y_test)

st.subheader("🤖 Model Comparison")
st.write(f"Linear Regression Accuracy: {lr_score:.2f}")
st.write(f"Random Forest Accuracy: {rf_score:.2f}")

# -------------------------------
# Prediction Section
# -------------------------------
st.subheader("🔮 Temperature Prediction")

humidity = st.slider("Humidity", 0, 100, 50)
wind_speed = st.slider("Wind Speed", 0, 50, 10)
rainfall = st.slider("Rainfall", 0, 200, 5)

if st.button("Predict Temperature"):
    input_data = np.array([[humidity, wind_speed, rainfall]])
    lr_pred = lr_model.predict(input_data)
    rf_pred = rf_model.predict(input_data)

    st.write(f"Linear Regression: {lr_pred[0]:.2f} °C")
    st.write(f"Random Forest: {rf_pred[0]:.2f} °C")

# -------------------------------
# 7-Day Future Forecast
# -------------------------------
st.subheader("📅 7-Day Future Forecast")

last_date = data['date'].max()
future_dates = [last_date + timedelta(days=i) for i in range(1, 8)]

future_predictions = []

for i in range(7):
    sample = X_test.sample(1, random_state=i)
    pred = rf_model.predict(sample)
    future_predictions.append(pred[0])

future_df = pd.DataFrame({
    "Date": future_dates,
    "Predicted Temperature": future_predictions
})

st.write(future_df)

fig2, ax2 = plt.subplots()
ax2.plot(future_df["Date"], future_df["Predicted Temperature"])
ax2.set_title("7-Day Forecast")
plt.xticks(rotation=45)
st.pyplot(fig2)
