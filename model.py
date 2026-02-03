import numpy as np
from sklearn.linear_model import LogisticRegression

model = LogisticRegression()

# Dummy training (replace later)
X_train = np.random.rand(20, 15)
y_train = np.array([0,1]*10)

model.fit(X_train, y_train)

def predict(features):
    prob = model.predict_proba([features])[0][1]
    label = "AI_GENERATED" if prob > 0.5 else "HUMAN"
    return label, float(prob)
