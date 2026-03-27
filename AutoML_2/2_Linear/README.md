# Summary of 2_Linear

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

4.7 seconds

### Metric details
|           |   0 |   1 |   2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|----:|----:|----:|-----------:|------------:|---------------:|----------:|
| precision |   1 |   1 |   1 |          1 |           1 |              1 |  0.180449 |
| recall    |   1 |   1 |   1 |          1 |           1 |              1 |  0.180449 |
| f1-score  |   1 |   1 |   1 |          1 |           1 |              1 |  0.180449 |
| support   |   4 |   4 |   4 |          1 |          12 |             12 |  0.180449 |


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
|                   |         0 |         1 |         2 |
|:------------------|----------:|----------:|----------:|
| intercept         | -0.332877 |  1.86217  | -1.52929  |
| sepal length (cm) | -1.07757  |  0.468356 |  0.609213 |
| sepal width (cm)  |  1.00063  | -0.315625 | -0.685005 |
| petal length (cm) | -1.74272  | -0.124979 |  1.8677   |
| petal width (cm)  | -1.65314  | -0.76921  |  2.42235  |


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
