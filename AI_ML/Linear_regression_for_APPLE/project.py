import os
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf


from sklearn.linear_model import LinearRegression
from sklearn.metrics import (mean_absolute_error, mean_squared_error, r2_score)

os.makedirs("plots", exist_ok=True)

print("Downloading data...")

stock = yf.Ticker("AAPL")

data = stock.history(period="5y", interval="1d", auto_adjust=True)  # FIX 1: was period="1d"

data = data.reset_index()

data.to_csv("apple_stock_data.csv", index=False)
print("Data downloaded Successfully!")
print()

df = pd.read_csv("apple_stock_data.csv")

df["Date"] = pd.to_datetime(df["Date"], utc=True)

print("First 5 rows: ")
print(df.head())

print("\nDataset Shape: ", df.shape)


plt.figure(figsize = (10,10))
plt.plot(df["Date"], df["Close"])

plt.title("Apple Historical Stock Prices")
plt.xlabel("Date")
plt.ylabel("Price")

plt.grid(True)
plt.tight_layout()
plt.show()


df["Day"] = np.arange(len(df))

X = df[["Day"]]
y = df["Close"]

split_index = int(len(X) * 0.8)

X_train, X_test = X.iloc[:split_index], X.iloc[split_index:]
y_train, y_test = y.iloc[:split_index], y.iloc[split_index:]

print("\nTraining samples: ", len(X_train))
print("Testing samples: ", len(X_test))

model = LinearRegression()
model.fit(X_train, y_train)
print("\nmodel training completed")
print("Intercept: ", model.intercept_)
print("Slope: ", model.coef_)

y_pred = model.predict(X_test)

results = pd.DataFrame({"Date":df["Date"].iloc[split_index:].values, "Actual Price": y_test, "Predicted Price": y_pred})  # FIX 2: was iloc[:split_index]

print("\nPredictions: ")
print(results.head(10))

mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("MAE: ", mae)
print("MSE: ", mse)
print("RMSE: ", rmse)
print("R2: ", r2)

baseline_pred = df["Close"].iloc[split_index - 1:-1].to_numpy()

baseline_mae = mean_absolute_error(y_test, baseline_pred)

print("Linear Regression MAE: ", mae)
print("Previous Close Baseline MAE: ", baseline_mae)

plt.figure(figsize = (10,10))

plt.plot(df["Date"].iloc[split_index:], y_test, label="Actual Price")
plt.plot(df["Date"].iloc[split_index:], y_pred, label="Predicted Price")

plt.title("Apple Stock Prices vs Predicted Price")
plt.xlabel("Date")
plt.ylabel("Price")

plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
