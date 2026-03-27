# Summary of 56_NearestNeighbors

[<< Go back](../README.md)


## k-Nearest Neighbors (Nearest Neighbors)
- **n_jobs**: -1
- **n_neighbors**: 3
- **weights**: distance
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

0.7 seconds

### Metric details
|           |   0 |        1 |        2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|----:|---------:|---------:|-----------:|------------:|---------------:|----------:|
| precision |   1 | 0.8      | 1        |   0.916667 |    0.933333 |       0.933333 |  0.150687 |
| recall    |   1 | 1        | 0.75     |   0.916667 |    0.916667 |       0.916667 |  0.150687 |
| f1-score  |   1 | 0.888889 | 0.857143 |   0.916667 |    0.915344 |       0.915344 |  0.150687 |
| support   |   4 | 4        | 4        |   0.916667 |   12        |      12        |  0.150687 |


## Confusion matrix
|              |   Predicted as 0 |   Predicted as 1 |   Predicted as 2 |
|:-------------|-----------------:|-----------------:|-----------------:|
| Labeled as 0 |                4 |                0 |                0 |
| Labeled as 1 |                0 |                4 |                0 |
| Labeled as 2 |                0 |                1 |                3 |

## Learning curves
![Learning curves](learning_curves.png)
## Confusion Matrix

![Confusion Matrix](confusion_matrix.png)


## Normalized Confusion Matrix

![Normalized Confusion Matrix](confusion_matrix_normalized.png)


## ROC Curve

![ROC Curve](roc_curve.png)


## Precision Recall Curve

![Precision Recall Curve](precision_recall_curve.png)



[<< Go back](../README.md)
