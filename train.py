import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
np.random.seed(42)
n_samples = 1000
data = pd.DataFrame({
    "ApplicantIncome": np.random.randint(2000,15000, n_samples),
    "LoanAmount": np.random.randint(50, 500, n_samples),
    "CreditScore": np.random.randint(300, 850, n_samples),
    "Employed": np.random.choice([0,1], size=n_samples, p=[0.2, 0.8])
})
score = (
    (data["CreditScore"] > 650).astype(int) * 2
    + (data["ApplicantIncome"] > data["LoanAmount"] * 15).astype(int)
    + data["Employed"]
)
data["LoanApproved"] = (score >= 3).astype(int)
X = data[["ApplicantIncome", "LoanAmount", "CreditScore", "Employed"]]
Y = data["LoanApproved"]
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, Y_train)
preds = model.predict(X_test)
print(f"Model accuracy: {accuracy_score(Y_test, preds) * 100:.2f}%")
joblib.dump(model, "model.pkl")
