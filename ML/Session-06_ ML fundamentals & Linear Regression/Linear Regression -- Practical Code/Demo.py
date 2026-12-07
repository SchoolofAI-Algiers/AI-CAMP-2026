import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

# 1. Dataset
X = np.array([40, 55, 65, 80, 95, 110, 125, 140, 155, 170]).reshape(-1, 1)
y = np.array([120, 165, 155, 230, 210, 295, 280, 350, 325, 410])

# 2. Split data: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 3. Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# 4. Predict on unseen data
y_pred = model.predict(X_test)

# 5. Evaluate the model
print("Test error (MSE):", mean_squared_error(y_test, y_pred))

# 6. Visualize
X_line = np.linspace(X.min(), X.max(), 100).reshape(-1, 1)

plt.scatter(X_train, y_train, label="Training data")
plt.scatter(X_test, y_test, color="green", label="Test data")
plt.plot(X_line, model.predict(X_line), color="red",
         label="Regression line")

plt.xlabel("Surface area (m²)")
plt.ylabel("Price (€ thousands)")
plt.title("House Price Prediction")
plt.legend()
plt.show()