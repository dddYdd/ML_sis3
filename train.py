import joblib
from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier


data = load_iris()
X, y = data.data, data.target


model = RandomForestClassifier(random_state=42)
model.fit(X, y)


joblib.dump(model, "model.joblib")
print("Модель обучена и сохранена!")