# Supervised Learning

Supervised learning means training a model using data that already contains correct answers.

## Types

### Classification

Classification predicts categories.

Examples:

- Sunny, Rainy, or Cloudy
- Spam or not spam
- Disease or no disease

### Regression

Regression predicts continuous numeric values.

Examples:

- House price
- Temperature
- Sales amount

## Common Algorithms

- Logistic Regression
- Decision Tree
- Random Forest
- Support Vector Machine
- K-Nearest Neighbors

## My Learning Note

For my first ML project, I used `RandomForestClassifier` because it is powerful, beginner-friendly, and works well for classification problems.

## Supervised Learning Workflow

```text
Labeled Dataset
    |
    v
Features and Target
    |
    v
Train-Test Split
    |
    v
Model Training
    |
    v
Predictions
    |
    v
Evaluation
```

## Feature and Target Example

For weather prediction:

```text
Features: temperature, humidity, wind_speed
Target  : weather
```

The model studies the relationship between the input features and the target label.

## Common Mistake

A beginner mistake is testing the model on the same data used for training. This can make the model look better than it really is.

That is why `train_test_split` is important.
