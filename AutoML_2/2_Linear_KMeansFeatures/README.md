# Summary of 2_Linear_KMeansFeatures

[<< Go back](../README.md)


## Logistic Regression (Linear)
- **n_jobs**: -1
- **num_class**: 3
- **explain_level**: 1

## Validation
 - **validation_type**: split
 - **train_ratio**: 0.9
 - **shuffle**: True
 - **stratify**: True

## Optimized metric
accuracy

## Training time

7.3 seconds

### Metric details
|           |   0 |   1 |   2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|----:|----:|----:|-----------:|------------:|---------------:|----------:|
| precision |   1 |   1 |   1 |          1 |           1 |              1 |   0.15822 |
| recall    |   1 |   1 |   1 |          1 |           1 |              1 |   0.15822 |
| f1-score  |   1 |   1 |   1 |          1 |           1 |              1 |   0.15822 |
| support   |   4 |   4 |   4 |          1 |          12 |             12 |   0.15822 |


## Confusion matrix
|              |   Predicted as 0 |   Predicted as 1 |   Predicted as 2 |
|:-------------|-----------------:|-----------------:|-----------------:|
| Labeled as 0 |                4 |                0 |                0 |
| Labeled as 1 |                0 |                4 |                0 |
| Labeled as 2 |                0 |                0 |                4 |

## Learning curves
![Learning curves](learning_curves.png)

## Coefficients

### Coefficients learner #1
|                   |           0 |         1 |         2 |
|:------------------|------------:|----------:|----------:|
| intercept         | -0.00360677 |  1.45885  | -1.45525  |
| sepal length (cm) | -0.439505   |  0.665297 | -0.225792 |
| sepal width (cm)  |  0.590582   |  0.186079 | -0.776662 |
| petal length (cm) | -0.805203   | -0.374421 |  1.17962  |
| petal width (cm)  | -0.773319   | -0.838589 |  1.61191  |
| Dist_Cluster_0    |  0.651879   | -0.984644 |  0.332765 |
| Dist_Cluster_1    | -0.824254   | -0.333687 |  1.15794  |
| Dist_Cluster_2    |  0.752956   | -0.404836 | -0.34812  |
| Dist_Cluster_3    |  0.632212   | -0.123411 | -0.508801 |
| Cluster           | -0.0102371  | -0.171339 |  0.181576 |


## Permutation-based Importance
![Permutation-based Importance](permutation_importance.png)
## Confusion Matrix

![Confusion Matrix](confusion_matrix.png)


## Normalized Confusion Matrix

![Normalized Confusion Matrix](confusion_matrix_normalized.png)


## ROC Curve

![ROC Curve](roc_curve.png)


## Precision Recall Curve

![Precision Recall Curve](precision_recall_curve.png)



[<< Go back](../README.md)
