# Data Preprocessing

Data preprocessing means preparing raw data before giving it to a machine learning model.

Good preprocessing can improve model performance more than changing the algorithm.

## Why Preprocessing Matters

Real-world data is often messy. It can contain:

- Missing values
- Duplicate rows
- Wrong data types
- Inconsistent labels
- Outliers
- Unnecessary columns

## Basic Steps

### 1. Check the Data

```python
print(data.head())
print(data.info())
print(data.describe())
```

### 2. Check Missing Values

```python
print(data.isnull().sum())
```

### 3. Remove Duplicates

```python
data = data.drop_duplicates()
```

### 4. Handle Missing Values

```python
data = data.dropna()
```

or fill values:

```python
data["age"] = data["age"].fillna(data["age"].mean())
```

### 5. Split Features and Target

```python
X = data[["temperature", "humidity", "wind_speed"]]
y = data["weather"]
```

## Encoding Categorical Data

Some models need text labels converted into numbers.

Example:

```text
Sunny  -> 0
Rainy  -> 1
Cloudy -> 2
```

Scikit-learn can handle target labels automatically in many classifiers, but feature columns usually need numeric values.

## Scaling

Some algorithms perform better when values are scaled.

Examples:

- Logistic Regression
- K-Nearest Neighbors
- Support Vector Machine
- Neural Networks

Tree-based models like Random Forest usually do not require scaling.

## My Rule

Before training any model, I should always understand and clean the dataset first.
