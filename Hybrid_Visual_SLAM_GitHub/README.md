# Hybrid Visual SLAM for Dynamic Indoor Localization and Mapping

A hybrid RGB-D Visual SLAM project that combines semantic dynamic-object filtering, learned visual features, geometric pose estimation, keyframe optimization, loop closure, pose-graph optimization, and dense 3D reconstruction.

> **Repository status:** This package contains project documentation, the figures embedded in the final report, and the reported sequence-wise evaluation tables. The original executable Python SLAM implementation and raw RGB-D recordings were not present among the project files available for packaging, so they are intentionally not fabricated or represented as included.

## System overview

- **Sensor:** Intel RealSense D435i RGB-D camera (the report also refers to D435/D435i).
- **Dynamic filtering:** YOLOv8n detects human regions; detected regions are masked before feature extraction.
- **Features:** ALIKE keypoint and descriptor extraction on the remaining image regions.
- **Matching and pose:** Brute-force descriptor matching followed by 3D–2D PnP with RANSAC outlier rejection.
- **Tracking and mapping:** Keyframe-based tracking with local bundle adjustment over a sliding window.
- **Loop closure and backend:** Descriptor similarity plus geometric verification; GTSAM pose-graph optimization.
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

This is a **documentation/results package**, not a runnable SLAM code release. See [`source_status/README.md`](source_status/README.md) before attempting installation or execution. `requirements.txt` lists the main Python ecosystem named in the report; exact versions and model-weight files were not supplied.

## Citation / attribution

Project title: *Hybrid VSLAM for Dynamic Indoor Localisation and Mapping*. Project report source supplied by the project author. Figures in `results/` and `assets/` are extracted from the supplied final project report and retain their original visual content.
