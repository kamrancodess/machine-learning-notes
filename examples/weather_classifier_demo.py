"""Small Scikit-learn classification demo for the notes repository."""

from pathlib import Path

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


BASE_DIR = Path(__file__).resolve().parents[1]
DATASET_PATH = BASE_DIR / "datasets" / "weather_sample.csv"


def main() -> None:
    """Train a simple weather classifier and print a sample prediction."""
    data = pd.read_csv(DATASET_PATH)

    features = data[["temperature", "humidity", "wind_speed"]]
    target = data["weather"]

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.3,
        random_state=42,
        stratify=target,
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(x_train, y_train)

    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)

    sample = pd.DataFrame(
        [[30, 82, 25]],
        columns=["temperature", "humidity", "wind_speed"],
    )
    sample_prediction = model.predict(sample)[0]

    print("Weather Classifier Demo")
    print("-----------------------")
    print(f"Accuracy: {accuracy * 100:.2f}%")
    print(f"Sample Input: temperature=30, humidity=82, wind_speed=25")
    print(f"Prediction: {sample_prediction}")


if __name__ == "__main__":
    main()
