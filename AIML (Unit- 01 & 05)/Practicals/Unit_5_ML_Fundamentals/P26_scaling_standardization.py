# Practical 26: Min-Max Scaling & Standardization
import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = np.array([[10], [20], [30], [40], [50]], dtype=float)
print("Min-Max Scaled:\n", MinMaxScaler().fit_transform(data).ravel())
print("Standardized:\n", np.round(StandardScaler().fit_transform(data).ravel(), 3))
