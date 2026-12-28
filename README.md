
# VEHISENSE
### Vehicle Intelligence and Sensing System

VEHISENSE is an AI-powered vehicle detection, tracking, counting, and parking occupancy monitoring system built using computer vision and deep learning.

The system processes video footage from a fixed camera to detect cars and motorcycles, track their movement, identify entry and exit events, and calculate parking occupancy.

## Project Overview

VEHISENSE uses a fine-tuned YOLOv8n model trained on a custom annotated vehicle dataset. OpenCV handles video processing and visualization, while a centroid-based tracking algorithm assigns and maintains vehicle IDs across frames.

The system focuses on two vehicle categories:

- Cars
- Motorcycles

## Key Features

- Custom dataset-based YOLOv8n fine-tuning.
- Car and motorcycle detection.
- Bounding-box detection and confidence scoring.
- Centroid-based vehicle tracking.
- Unique vehicle ID assignment.
- Virtual gate-based crossing detection.
- Bidirectional IN and OUT counting.
- Separate counters for cars and motorcycles.
- Parking occupancy calculation.
- Processed video output with an information overlay.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyTorch | Deep learning framework |
| YOLOv8n | Vehicle detection |
| Ultralytics | Model training and inference |
| OpenCV | Video processing and visualization |
| NumPy | Numerical operations |
| Git & GitHub | Version control |

## Dataset

The model was trained using a custom annotated vehicle dataset.

| Dataset Split | Images |
|---|---:|
| Training | 960 |
| Validation | 120 |
| Testing | 120 |
| **Total** | **1,200** |

The dataset contains two classes:

| Class ID | Vehicle Category |
|---|---|
| 0 | Car |
| 1 | Motorcycle |

A total of 8,363 bounding-box annotations were used.

## Model Training

VEHISENSE uses the pretrained `yolov8n.pt` model as its starting point.

The model was fine-tuned using the custom annotated dataset with the following configuration:

| Parameter | Value |
|---|---|
| Base model | YOLOv8n |
| Epochs configured | 100 |
| Epochs completed | 83 |
| Image size | 640 × 640 |
| Batch size | 4 |
| Training device | NVIDIA GPU |

Training stopped early because of the configured early-stopping mechanism.

### Test Set Performance

The following metrics were obtained on the held-out test dataset:

| Metric | Score |
|---|---:|
| Precision | 95.58% |
| Recall | 88.17% |
| mAP@50 | 96.02% |
| mAP@50-95 | 76.47% |

These results represent performance on the test dataset and should not be interpreted as guaranteed accuracy on every real-world camera feed.

### Trained Model

The best-performing model weights were saved at:

`outputs/training/vehisense_yolov8n/weights/best.pt`

Model weights are excluded from this Git repository.

## System Architecture

The VEHISENSE processing pipeline follows these stages:

1. **Video Input:** Read video footage using OpenCV.
2. **Vehicle Detection:** Detect cars and motorcycles using the fine-tuned YOLOv8n model.
3. **Detection Filtering:** Apply class-specific confidence thresholds and process bounding boxes.
4. **Vehicle Tracking:** Assign and maintain vehicle IDs using centroid-based tracking.
5. **Virtual Gate:** Use a virtual counting line to identify vehicle crossings.
6. **Direction Detection:** Determine whether a vehicle is entering or exiting.
7. **Vehicle Counting:** Maintain separate IN and OUT counts for each vehicle class.
8. **Occupancy Monitoring:** Calculate occupancy from entry and exit counts.
9. **Visualization:** Display bounding boxes, tracking IDs, and counting statistics.

## Parking Occupancy Calculation

The system calculates occupancy using:

**Current Occupancy = Total Vehicles IN − Total Vehicles OUT**

Separate occupancy values are maintained for cars and motorcycles.

## Project Structure

```text
VEHISENSE/
├── configs/
├── data/
│   ├── annotations/
│   ├── processed/
│   └── raw/
├── docs/
├── models/
├── outputs/
│   ├── logs/
│   └── videos/
├── src/
│   ├── counting/
│   ├── detection/
│   ├── tracking/
│   └── visualization/
├── tests/
├── VEHISENSE.ipynb
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Project Status

**Development Stage: Core Pipeline Implemented**

| Component | Status |
|---|---|
| Project setup and environment | Completed |
| Dataset preparation and validation | Completed |
| YOLOv8n fine-tuning | Completed |
| Model evaluation | Completed |
| Vehicle detection | Implemented |
| Centroid-based tracking | Implemented |
| Virtual gate crossing detection | Implemented |
| IN/OUT counting | Implemented |
| Occupancy calculation | Implemented |
| Video processing and visualization | Implemented |
| Extended real-world validation | Pending |

The integrated pipeline has been executed on a short parking-gate test video. Further testing with longer real-world footage is required to assess counting accuracy and reliability.

## Future Improvements

- Extended real-world video testing.
- Improved tracking under occlusion and missed detections.
- Configurable counting lines and camera settings.
- Multiple camera support.
- Parking capacity alerts.
- Detailed vehicle movement analytics.
- Performance optimization.

## License

To be determined.
