# Classification Algorithms

Classification is used when the output is a category.

Examples:

- Sunny, Rainy, Cloudy
- Spam or not spam
- Pass or fail
- Fraud or not fraud

## Logistic Regression

Despite the name, Logistic Regression is commonly used for classification.

Best for:

- Simple binary classification
- Interpretable baseline models

## Decision Tree

A Decision Tree makes decisions using question-like splits.

Example:

```text
Is humidity > 80?
    Yes -> Rainy
    No  -> Check temperature
```

Best for:

- Easy explanation
- Small to medium datasets

## Random Forest

Random Forest combines many decision trees to make stronger predictions.

Best for:

- Classification projects
- Tabular datasets
- Beginner ML projects
- Reducing overfitting compared to a single decision tree

## K-Nearest Neighbors

KNN predicts based on the nearest examples.

Best for:

- Simple pattern-based classification
- Small datasets

Needs:

- Feature scaling
- Careful choice of `k`

## Support Vector Machine

SVM tries to find a boundary that separates classes.

Best for:

- Smaller datasets
- Clear separation between classes

## Algorithm Comparison

| Algorithm | Easy to Understand | Needs Scaling | Good Baseline |
|---|---:|---:|---:|
| Logistic Regression | Yes | Yes | Yes |
| Decision Tree | Yes | No | Yes |
| Random Forest | Medium | No | Yes |
| KNN | Yes | Yes | Sometimes |
| SVM | Medium | Yes | Sometimes |

## My Current Favorite

For beginner classification projects, `RandomForestClassifier` is a strong choice because it works well on tabular data and does not require heavy preprocessing.
