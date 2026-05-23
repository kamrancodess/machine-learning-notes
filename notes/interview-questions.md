# Machine Learning Interview Questions

These are beginner-friendly interview questions I use for revision.

## Basic Questions

### What is Machine Learning?

Machine Learning is a field of AI where computers learn patterns from data and make predictions without being explicitly programmed for every rule.

### What is the difference between features and target?

Features are input columns used for prediction. The target is the output column the model learns to predict.

### What is supervised learning?

Supervised learning uses labeled data, meaning the dataset already contains correct answers.

### What is classification?

Classification predicts categories, such as Sunny, Rainy, or Cloudy.

### What is regression?

Regression predicts continuous numeric values, such as price or temperature.

## Model Training Questions

### Why do we split data into training and testing sets?

To train the model on one part of the data and test it on unseen examples.

### What is overfitting?

Overfitting happens when a model memorizes training data and performs poorly on new data.

### What is underfitting?

Underfitting happens when a model is too simple and fails to learn important patterns.

### What is accuracy?

Accuracy is the percentage of correct predictions.

### Why is accuracy not always enough?

Accuracy can be misleading if the dataset is imbalanced or if some errors are more serious than others.

## Scikit-learn Questions

### What is `train_test_split`?

It splits a dataset into training and testing parts.

### What does `model.fit()` do?

It trains the model using the training data.

### What does `model.predict()` do?

It makes predictions on new input data.

### Why do we save a model?

To reuse it later without retraining every time.

## Practical Question

### Explain your first ML project.

My first ML project was a Weather Prediction ML App. It predicts Sunny, Rainy, or Cloudy weather using temperature, humidity, and wind speed. I trained a Random Forest classifier, saved it with Joblib, and built a Streamlit app for user interaction.
