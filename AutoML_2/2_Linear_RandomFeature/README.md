# Summary of 2_Linear_RandomFeature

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

0.9 seconds

### Metric details
|           |   0 |   1 |   2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|----:|----:|----:|-----------:|------------:|---------------:|----------:|
| precision |   1 |   1 |   1 |          1 |           1 |              1 |  0.188376 |
| recall    |   1 |   1 |   1 |          1 |           1 |              1 |  0.188376 |
| f1-score  |   1 |   1 |   1 |          1 |           1 |              1 |  0.188376 |
| support   |   4 |   4 |   4 |          1 |          12 |             12 |  0.188376 |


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
|                   |          0 |          1 |          2 |
|:------------------|-----------:|-----------:|-----------:|
| intercept         | -0.331817  |  1.85797   | -1.52616   |
| sepal length (cm) | -1.07956   |  0.462553  |  0.617004  |
| sepal width (cm)  |  0.99034   | -0.310725  | -0.679615  |
| petal length (cm) | -1.74578   | -0.118311  |  1.86409   |
| petal width (cm)  | -1.65616   | -0.770093  |  2.42625   |
| random_feature    | -0.0137061 |  0.0638125 | -0.0501064 |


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
