# Hybrid Visual SLAM for Dynamic Indoor Localization and Mapping

A hybrid RGB-D Visual SLAM project repository containing the research documentation, reported results, and a runnable reference implementation for dynamic-object filtering, RGB-D visual odometry, PnP-RANSAC pose estimation, trajectory export, and Open3D TSDF reconstruction.

> **Important:** The original experimental source code and raw RGB-D recordings were not found in the supplied files. The `run_slam.py` pipeline and modules under `src/` are a newly written, clearly labelled reference implementation based on the report methodology. They are not the original code and do not reproduce the reported results. This baseline uses ORB + PnP-RANSAC; ALIKE, GTSAM pose-graph optimization, local bundle adjustment, and loop closure remain research extensions.

## System overview

- **Sensor:** Intel RealSense D435i RGB-D camera (the report also refers to D435/D435i).
- **Dynamic filtering:** YOLOv8n detects human regions; detected regions are masked before feature extraction.
- **Features in the report:** ALIKE keypoint and descriptor extraction.
- **Runnable baseline in this repository:** OpenCV ORB features (used because the original ALIKE implementation/checkpoint was not supplied).
- **Matching and pose:** Brute-force descriptor matching followed by 3D–2D PnP with RANSAC outlier rejection.
- **Tracking and mapping:** Keyframe-based tracking with local bundle adjustment over a sliding window.
- **Loop closure and backend in the report:** Descriptor similarity plus geometric verification; GTSAM pose-graph optimization. These are not implemented in the current baseline.
- **Dense reconstruction:** Open3D TSDF volumetric integration.
- **Evaluation:** ORB-SLAM3 comparison using RTAB-Map-generated reference trajectories as approximate ground truth; ATE and RPE metrics.

## Results at a glance

The report evaluates four custom indoor sequences: Mechanical Lab, DSP Lab I (open trajectory), DSP Lab II, and HSIS Lab (loop closure). Performance is mixed rather than universally better: the proposed method improves some ATE metrics and some RPE metrics, while ORB-SLAM3 is better on other metrics and sequences. See [`docs/results_analysis.md`](docs/results_analysis.md) for the full tables and caveats.

## Repository structure

```text
Hybrid_Visual_SLAM_GitHub/
├── README.md
├── requirements.txt
├── .gitignore
├── run_slam.py
├── src/hybrid_slam/
│   ├── dataset.py
│   ├── dynamic_filter.py
│   ├── odometry.py
│   ├── mapping.py
│   └── trajectory.py
├── configs/
├── examples/
├── docs/
│   ├── methodology.md
│   ├── results_analysis.md
│   └── project_summary.pdf
├── assets/architecture/
└── results/
    ├── sequence_1_mechanical_lab/
    ├── sequence_2_dsp_lab_i/
    ├── sequence_3_dsp_lab_ii/
    └── sequence_4_hsis_lab/
```

## Dataset sequences

| Sequence | Environment | Scenario |
|---|---|---|
| 1 | Mechanical Lab | Cluttered environment with people and complex visual features |
| 2 | DSP Lab I | Open-ended trajectory; drift without loop closure |
| 3 | DSP Lab II | Regular lab environment with moderate activity |
| 4 | HSIS Lab | Closed-loop sequence with changing viewpoints, lighting, furniture, and human activity |

The report states that more than 30 indoor sequences were recorded and four were selected for detailed evaluation. The RGB-D data was captured using RealSense D435i and recorded as ROS bag files, then prepared in a TUM RGB-D-compatible format.

## Run status

The repository now includes a **runnable reference baseline**, not the original full research implementation. See [`source_status/README.md`](source_status/README.md) and [`docs/code_guide.md`](docs/code_guide.md) for limitations and setup. The YOLO model weights are downloaded by Ultralytics on first use when available.

## Citation / attribution

Project title: *Hybrid VSLAM for Dynamic Indoor Localisation and Mapping*. Project report source supplied by the project author. Figures in `results/` and `assets/` are extracted from the supplied final project report and retain their original visual content.
