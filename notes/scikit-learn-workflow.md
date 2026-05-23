# Scikit-learn Workflow

This is the common workflow I follow when building beginner ML projects with Scikit-learn.

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

data = pd.read_csv("dataset.csv")

X = data[["feature_1", "feature_2"]]
y = data["target"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
)

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

print(f"Accuracy: {accuracy * 100:.2f}%")
```

## Key Idea

The goal is to keep the process clear, repeatable, and easy to debug.

## Saving a Model

After training, a model can be saved with Joblib:

```python
import joblib

joblib.dump(model, "model.pkl")
```

Load it again:

```python
loaded_model = joblib.load("model.pkl")
```

## Professional Workflow Tips

- Keep dataset paths clear
- Use meaningful variable names
- Validate required columns
- Print clean evaluation results
- Save trained models only after successful training
- Keep training code separate from app code

## Common Project Files

```text
dataset.csv
train_model.py
predictor.py
model.pkl
requirements.txt
README.md
```
