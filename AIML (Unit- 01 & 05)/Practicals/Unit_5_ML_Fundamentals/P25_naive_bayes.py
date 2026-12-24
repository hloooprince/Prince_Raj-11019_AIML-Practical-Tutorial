# Practical 25: Simple Naive Bayes Classifier
import numpy as np
from sklearn.naive_bayes import GaussianNB

X = np.array([[1, 2], [2, 3], [6, 7], [7, 8]])
y = np.array([0, 0, 1, 1])

model = GaussianNB().fit(X, y)
print("Prediction for [2, 2]:", model.predict([[2, 2]])[0])
print("Prediction for [6, 8]:", model.predict([[6, 8]])[0])
