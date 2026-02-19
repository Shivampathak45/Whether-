import mysql.connector
import pandas as pd
import numpy as np
from datetime import datetime

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="shiva",
    database="weather_project"
)

cursor = conn.cursor()

start_date = datetime(2015, 1, 1)
end_date = datetime(2024, 12, 31)

dates = pd.date_range(start_date, end_date)

print("Inserting data...")


for date in dates:

    month = date.month

    # Temperature pattern
    if month in [4,5,6]:
        temp = np.random.uniform(35, 45)
    elif month in [12,1,2]:
        temp = np.random.uniform(5, 20)
    else:
        temp = np.random.uniform(20, 35)

    # Rainfall pattern
    if month in [7,8,9]:
        rainfall = np.random.uniform(100, 300)
        humidity = np.random.uniform(70, 95)
    else:
        rainfall = np.random.uniform(0, 50)
        humidity = np.random.uniform(30, 70)

    wind_speed = np.random.uniform(5, 25)

    cursor.execute("""
        INSERT INTO weather_data (date, temperature, humidity, rainfall, wind_speed)
        VALUES (%s, %s, %s, %s, %s)
    """, (date.date(), temp, humidity, rainfall, wind_speed))

conn.commit()
cursor.close()
conn.close()

print("✅ 10 Years Data Inserted Successfully!")
