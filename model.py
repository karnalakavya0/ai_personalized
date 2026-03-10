import numpy as np
from sklearn.tree import DecisionTreeClassifier

# training data
X = np.array([
    [30], [40], [50], [60], [70], [80], [90]
])

y = [
    "Beginner",
    "Beginner",
    "Intermediate",
    "Intermediate",
    "Advanced",
    "Advanced",
    "Advanced"
]

model = DecisionTreeClassifier()
model.fit(X,y)

def recommend(score):
    result = model.predict([[score]])
    return result[0]