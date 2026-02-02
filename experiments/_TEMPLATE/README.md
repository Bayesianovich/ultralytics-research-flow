# Experiment Name: [Date]_[Short-Description]

## 1. Configuration
- **Base Model**: `yolov8n.pt`
- **Data**: `coco8.yaml` (or path to dataset version)
- **Epochs**: 100
- **Image Size**: 640
- **Batch Size**: 16

## 2. Changes / Hypothesis
> Describe what is different in this experiment compared to the baseline.
> e.g., "Changed learning rate scheduler to CosineAnnealing and increased mosaic augmentation to 0.8."

## 3. Command
```bash
yolo task=detect mode=train model=yolov8n.pt data=coco8.yaml epochs=100 name=exp_name
```

## 4. Results (Best)
| Metric | Value |
| :--- | :--- |
| mAP50 | 0.00 |
| mAP50-95 | 0.00 |
| Precision | 0.00 |
| Recall | 0.00 |

## 5. Analysis
> What did we learn? Is this better than baseline?
