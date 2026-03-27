# Summary of 2_Linear_GoldenFeatures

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

1.1 seconds

### Metric details
|           |   0 |   1 |   2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|----:|----:|----:|-----------:|------------:|---------------:|----------:|
| precision |   1 |   1 |   1 |          1 |           1 |              1 |  0.110976 |
| recall    |   1 |   1 |   1 |          1 |           1 |              1 |  0.110976 |
| f1-score  |   1 |   1 |   1 |          1 |           1 |              1 |  0.110976 |
| support   |   4 |   4 |   4 |          1 |          12 |             12 |  0.110976 |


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
|                                             |         0 |           1 |          2 |
|:--------------------------------------------|----------:|------------:|-----------:|
| intercept                                   |  0.326927 |  2.3889     | -2.71582   |
| sepal length (cm)                           | -0.416777 |  0.0108332  |  0.405944  |
| sepal width (cm)                            |  0.43452  | -0.0579585  | -0.376561  |
| petal length (cm)                           | -0.541613 | -0.102047   |  0.643661  |
| petal width (cm)                            | -0.470072 | -0.238806   |  0.708877  |
| sepal length (cm)_ratio_petal length (cm)   |  0.661977 | -0.426545   | -0.235432  |
| petal length (cm)_ratio_sepal length (cm)   | -0.607839 |  0.00367952 |  0.60416   |
| petal width (cm)_ratio_sepal length (cm)    | -0.50763  | -0.162847   |  0.670477  |
| sepal length (cm)_ratio_petal width (cm)    |  0.404014 | -0.309169   | -0.0948453 |
| petal width (cm)_multiply_sepal length (cm) | -0.417656 | -0.322544   |  0.7402    |
| petal width (cm)_ratio_sepal width (cm)     | -0.521397 | -0.335952   |  0.857349  |
| sepal width (cm)_ratio_petal width (cm)     |  0.409659 | -0.326016   | -0.083643  |
| petal width (cm)_multiply_petal length (cm) | -0.378779 | -0.553709   |  0.932487  |
| sepal length (cm)_diff_petal length (cm)    |  0.554489 |  0.174219   | -0.728707  |
| sepal width (cm)_diff_petal length (cm)     |  0.582064 |  0.0783034  | -0.660367  |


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
