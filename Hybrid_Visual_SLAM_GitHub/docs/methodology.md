# Methodology

## 1. RGB-D acquisition and preprocessing

Synchronized colour and depth frames are captured using an Intel RealSense D435i. The report describes ROS bag recording and preprocessing to align RGB/depth data, reduce depth noise, and convert depth values to metric scale. It also describes conversion to a TUM RGB-D-compatible dataset structure.

## 2. Semantic dynamic-object filtering

YOLOv8n is used to detect human regions in the colour frame. Detected dynamic regions are masked so that features from moving people are excluded from subsequent matching and pose estimation. The intent is to reduce false correspondences caused by independently moving objects.

## 3. Learned feature extraction and matching

ALIKE extracts keypoints and descriptors from the remaining static image regions. The report describes brute-force descriptor matching between frames. Learned features are intended to improve repeatability in low-texture or illumination-varying indoor scenes.

## 4. RGB-D pose estimation

Depth values are used to back-project image keypoints into 3D. Matched 3D–2D correspondences are passed to a Perspective-n-Point (PnP) solver with RANSAC to reject outliers and estimate the camera's six-degree-of-freedom motion.

## 5. Keyframes and local refinement

A keyframe-based structure stores selected frames, feature descriptors, camera poses, and 3D landmarks. A sliding-window tracking approach estimates local motion. Local Bundle Adjustment refines recent camera poses and landmark positions by minimizing reprojection error.

## 6. Loop closure and global optimization

Previously visited locations are detected using descriptor similarity and geometric verification. Valid loop constraints are added to a pose graph. GTSAM is used to optimize the graph and reduce accumulated trajectory drift, improving global consistency.

## 7. Dense mapping

Open3D TSDF volumetric integration fuses depth observations using optimized keyframe poses to produce a dense 3D reconstruction / point-cloud representation of the indoor environment.

## 8. Evaluation protocol

ORB-SLAM3 is used as the baseline. RTAB-Map-generated optimized reference trajectories are used as **approximate ground truth**, not motion-capture ground truth. The report uses Absolute Trajectory Error (ATE) to assess global trajectory alignment and Relative Pose Error (RPE) to assess local relative-motion accuracy. Translation and rotation are reported separately.

## Important implementation note

This methodology is transcribed from the supplied project report. The source code, trained YOLO weights, ALIKE model checkpoint, exact parameter configuration, and raw ROS bag dataset were not included in the files available for this repository package. Therefore, this document describes the reported pipeline; it does not imply that the implementation is reproduced or executable from this package alone.
