# Basketball Motion Analytics

A computer vision project exploring basketball player movement, transition offense, and spatial analytics from single-camera game footage.

## Overview

The goal is to transform basketball footage into measurable insights useful for coaching, scouting, and sports analytics using object detection, multi-object tracking, and court calibration.

The initial case study focuses on a Jared McCain transition play against the San Antonio Spurs.

## Technical Stack

- Python
- YOLO11 — player and basketball detection
- ByteTrack — multi-object tracking
- OpenCV — video processing and court geometry

## Pipeline

```text
Video → Object Detection → Multi-Object Tracking
      → Court Calibration → Motion Metrics → Visualization
```

## Planned Metrics

- Player speed and acceleration
- Distance traveled
- Defender separation and closing speed
- Time from steal to shot
- Shot location and outcome
- Top-down player trajectories

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install ultralytics opencv-python
python track_jared.py
```

Place an authorized local video in `data/jared_cropped_full.mov` before running the tracker.

## Project Status

Early prototype. The initial detection and tracking pipeline is in place. Court calibration, metric estimation, performance optimization, and validation are planned. Physical measurements will be reported as estimates until validated.

## Footage

[Reference play — NBA on X](https://twitter.com/NBA/status/2056548724118085838)

Third-party footage is not included in this repository. Users must obtain appropriate permission for any footage they process or publish.
