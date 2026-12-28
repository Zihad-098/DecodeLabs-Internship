# Iris Flower Classification (KNN)

DecodeLabs AI Industrial Training, Project 2.

A supervised learning model that predicts the species of an Iris flower from four measurements, using K-Nearest Neighbors.

## Dataset
The Iris dataset, loaded with `load_iris()` from scikit-learn.

- 150 samples, 50 per class
- 4 features: sepal length, sepal width, petal length, petal width (cm)
- 3 classes: setosa, versicolor, virginica

## Workflow
1. Load and explore the dataset
2. Split it into 80% training (120) and 20% testing (30), shuffled and stratified
3. Choose K (1 to 15) with 5-fold cross-validation on the training data
4. Scale the features with `StandardScaler`
5. Train `KNeighborsClassifier` with the best K (5)
6. Evaluate with accuracy, F1 score and a confusion matrix
7. Predict sample flowers

## Results
| Metric | Score |
|---|---|
| Accuracy | 0.933 |
| Macro F1 score | 0.933 |

Confusion matrix (rows = actual, columns = predicted):

| | setosa | versicolor | virginica |
|---|---|---|---|
| **setosa** | 10 | 0 | 0 |
| **versicolor** | 0 | 10 | 0 |
| **virginica** | 0 | 2 | 8 |

The only errors were two virginica flowers predicted as versicolor.

## How to Run
Open `iris-flower-classification-knn.ipynb` in Google Colab or Jupyter and run all cells.

## Tools
Python, scikit-learn

## What I Learned
Data splitting, feature scaling, how KNN works, and how to evaluate a classification model.
