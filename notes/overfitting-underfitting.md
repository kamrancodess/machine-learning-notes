# Overfitting and Underfitting

Overfitting and underfitting are two common problems in Machine Learning.

## Underfitting

Underfitting happens when the model is too simple and cannot learn the pattern.

Signs:

- Low training accuracy
- Low testing accuracy
- Model misses obvious patterns

Example:

```text
Using a straight line for a very complex pattern
```

## Overfitting

Overfitting happens when the model memorizes training data instead of learning general patterns.

Signs:

- Very high training accuracy
- Low testing accuracy
- Model performs badly on new data

Example:

```text
Model remembers exact training examples but fails on real-world inputs
```

## Good Fit

A good model performs well on both training data and testing data.

```text
Training performance: good
Testing performance : good
```

## How to Reduce Overfitting

- Use more data
- Reduce model complexity
- Use cross-validation
- Tune hyperparameters
- Remove noisy features
- Use regularization

## My Reminder

A model should learn patterns, not memorize examples.
