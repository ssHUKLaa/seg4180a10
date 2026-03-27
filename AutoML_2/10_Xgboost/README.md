# Summary of 10_Xgboost

[<< Go back](../README.md)


## Extreme Gradient Boosting (Xgboost)
- **n_jobs**: -1
- **objective**: multi:softprob
- **eta**: 0.15
- **max_depth**: 6
- **min_child_weight**: 25
- **subsample**: 0.5
- **colsample_bytree**: 0.5
- **eval_metric**: accuracy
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
|           |        0 |   1 |   2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|---------:|----:|----:|-----------:|------------:|---------------:|----------:|
| precision | 0.333333 |   0 |   0 |   0.333333 |    0.111111 |       0.111111 |   1.09861 |
| recall    | 1        |   0 |   0 |   0.333333 |    0.333333 |       0.333333 |   1.09861 |
| f1-score  | 0.5      |   0 |   0 |   0.333333 |    0.166667 |       0.166667 |   1.09861 |
| support   | 4        |   4 |   4 |   0.333333 |   12        |      12        |   1.09861 |


## Confusion matrix
|              |   Predicted as 0 |   Predicted as 1 |   Predicted as 2 |
|:-------------|-----------------:|-----------------:|-----------------:|
| Labeled as 0 |                4 |                0 |                0 |
| Labeled as 1 |                4 |                0 |                0 |
| Labeled as 2 |                4 |                0 |                0 |

## Learning curves
![Learning curves](learning_curves.png)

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
