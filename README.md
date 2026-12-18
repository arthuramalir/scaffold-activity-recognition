# Structured recognition of scaffold assembly activities

I evaluated whether predicting the scaffold component and action direction separately improved eight-class recognition. The official evaluation covers 89 clips. The flat comparator fits one logistic head to concatenated text, external-camera and motion-capture features.

| Frozen comparison | Macro-F1 |
| --- | ---: |
| Flat three-input classifier | 0.657 |
| Structured three-input classifier | 0.741 |
| Structured text and external camera | 0.747 |
| Routed text | 0.757 |

The structured three-input pipeline gained 8.4 percentage points over the tested flat pipeline. This comparison changes the classifier as well as the label representation. Routed text achieved the highest macro-F1.

Run `python evaluate.py` with Python 3.9 or newer to reconstruct macro-F1 from the official aggregate confusion matrices. Each row represents the true class and each column the prediction. The script scores each class and takes the unweighted mean. The results directory includes the selected text and flat settings. This release reproduces evaluation from counts. Training requires the original course inputs.
