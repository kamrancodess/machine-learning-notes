# Model Evaluation

Model evaluation helps us understand how well a trained model performs on unseen data.

## Train-Test Split

The dataset is divided into:

- Training data: used to teach the model
- Testing data: used to check model performance

## Accuracy

Accuracy tells us the percentage of correct predictions.

```text
Accuracy = Correct Predictions / Total Predictions
```

## Classification Report

A classification report usually includes:

- Precision
- Recall
- F1-score
- Support

## Important Reminder

High accuracy is good, but it should be checked carefully. A model can look accurate if the dataset is too simple or too small.

## Precision

Precision answers:

```text
When the model predicts a class, how often is it correct?
```

Useful when false positives are costly.

## Recall

Recall answers:

```text
Out of all real examples of a class, how many did the model find?
```

Useful when missing a positive case is costly.

## F1-Score

F1-score balances precision and recall.

```text
F1-score = balance between precision and recall
```

## Confusion Matrix

A confusion matrix shows correct and wrong predictions for each class.

For classification projects, I should check more than accuracy:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

## Evaluation Checklist

- Did I split the data correctly?
- Is the test set unseen by the model?
- Is the dataset balanced?
- Are the predictions useful in real life?
- Is the model overfitting?
