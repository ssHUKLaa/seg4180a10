# Summary of 3_Default_LightGBM_KMeansFeatures

[<< Go back](../README.md)


## LightGBM
- **n_jobs**: -1
- **objective**: multiclass
- **num_leaves**: 63
- **learning_rate**: 0.05
- **feature_fraction**: 0.9
- **bagging_fraction**: 0.9
- **min_data_in_leaf**: 10
- **metric**: custom
- **custom_eval_metric_name**: accuracy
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

1.6 seconds

### Metric details
|           |   0 |        1 |        2 |   accuracy |   macro avg |   weighted avg |   logloss |
|:----------|----:|---------:|---------:|-----------:|------------:|---------------:|----------:|
| precision |   1 | 1        | 0.8      |   0.916667 |    0.933333 |       0.933333 |  0.958162 |
| recall    |   1 | 0.75     | 1        |   0.916667 |    0.916667 |       0.916667 |  0.958162 |
| f1-score  |   1 | 0.857143 | 0.888889 |   0.916667 |    0.915344 |       0.915344 |  0.958162 |
| support   |   4 | 4        | 4        |   0.916667 |   12        |      12        |  0.958162 |


## Confusion matrix
|              |   Predicted as 0 |   Predicted as 1 |   Predicted as 2 |
|:-------------|-----------------:|-----------------:|-----------------:|
| Labeled as 0 |                4 |                0 |                0 |
| Labeled as 1 |                0 |                3 |                1 |
| Labeled as 2 |                0 |                0 |                4 |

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
