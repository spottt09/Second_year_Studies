import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error


data = pd.read_csv('data.csv')

X = data[["StudyTime"]]
y = data["Score"]


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, train_size=0.8)
model = LinearRegression()
model.fit(X_train, y_train)

print(f"Slope (weight): {model.coef_[0]:.2f}")
print(f"Intercept (bias): {model.intercept_:.2f}")

y_pred = model.predict(X_test)

print(f"Mean squared error: {mean_squared_error(y_test, y_pred):.2f}")


plt.scatter(X, y, label="Students")
plt.plot(X, model.predict(X), color="red", label="Regression line")
plt.xlabel("Study hours")
plt.ylabel("Score")
plt.title("Study Hours vs Score")
plt.show()

print(f" Y = {model.coef_[0]:.2f}x + {model.intercept_:.2f}")
