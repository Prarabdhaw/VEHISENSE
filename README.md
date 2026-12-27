
# VEHISENSE
### Vehicle Intelligence and Sensing System

**VEHISENSE** is a computer vision-based vehicle detection, tracking, and parking occupancy monitoring system. It uses deep learning and video processing techniques to identify vehicles, track their movement, and automatically count vehicles entering and leaving a parking area.

## Project Overview

The system processes video footage from a fixed surveillance camera to monitor vehicle movement through a designated entrance or exit.

It focuses on two vehicle categories:

- Cars
- Motorcycles

The system detects vehicles, assigns unique tracking IDs, determines their movement direction across a virtual counting line, and maintains separate entry and exit counts for each vehicle category.

## Key Features

- Vehicle detection using YOLOv8n.
- Fine-tuning with a custom annotated vehicle dataset.
- Car and motorcycle classification.
- Bounding-box detection and Non-Maximum Suppression (NMS).
- Centroid-based vehicle tracking.
- Unique vehicle ID assignment.
- Virtual line-based entry and exit detection.
- Separate IN and OUT vehicle counters.
- Real-time vehicle monitoring and visualization.
- Parking occupancy calculation.
- Processed video output with an information overlay.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyTorch | Deep learning framework |
| YOLOv8n | Vehicle detection |
| Ultralytics | YOLO training and inference |
| OpenCV | Video processing and visualization |
| NumPy | Numerical operations |
| Git | Version control |

## System Architecture

The proposed system follows this processing pipeline:

1. **Video Input:** Capture video from a fixed surveillance camera using OpenCV.
2. **Vehicle Detection:** Detect cars and motorcycles using a fine-tuned YOLOv8n model.
3. **Detection Processing:** Process bounding boxes and remove duplicate detections using NMS.
4. **Vehicle Tracking:** Track detected vehicles across consecutive frames using centroid-based tracking.
5. **Virtual Gate:** Define a virtual counting line to identify vehicle crossings.
6. **Direction Detection:** Determine whether a vehicle is entering or exiting.
7. **Vehicle Counting:** Maintain separate IN and OUT counts for cars and motorcycles.
8. **Occupancy Monitoring:** Calculate current parking occupancy.
9. **Visualization:** Display detection results, tracking IDs, movement directions, and counting statistics.

## Vehicle Classes

| Class ID | Vehicle Category |
|---|---|
| 0 | Car |
| 1 | Motorcycle |

## Parking Occupancy Calculation

The system calculates current occupancy using:

**Current Occupancy = Total Vehicles IN − Total Vehicles OUT**

Separate counters are maintained for cars and motorcycles.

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
├── .gitignore
└── README.md
```

## Development Roadmap

- [ ] Project initialization and environment setup
- [ ] Dataset preparation and validation
- [ ] YOLOv8n model configuration
- [ ] Model fine-tuning
- [ ] Vehicle detection evaluation
- [ ] Centroid-based tracking implementation
- [ ] Virtual gate implementation
- [ ] Entry and exit counting
- [ ] Parking occupancy calculation
- [ ] Real-time visualization
- [ ] Complete system integration
- [ ] Testing and performance evaluation
- [ ] Final documentation

## Project Status

**Current Stage:** Initial project setup and repository initialization.

## Future Improvements

- Multiple camera support.
- Configurable virtual counting lines.
- Parking capacity alerts.
- Detection and tracking performance optimization.
- Detailed vehicle movement analytics.

## License

To be determined.
