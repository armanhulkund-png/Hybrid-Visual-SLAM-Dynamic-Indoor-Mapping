"""Run the reference RGB-D dynamic visual-odometry + TSDF pipeline."""
import argparse
import sys
from pathlib import Path
import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from hybrid_slam.dataset import load_rgbd_sequence
from hybrid_slam.dynamic_filter import DynamicObjectFilter
from hybrid_slam.odometry import FeatureTracker
from hybrid_slam.mapping import TSDFMapper
from hybrid_slam.trajectory import write_tum_trajectory


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--association", required=True, help="TUM-style association.txt")
    p.add_argument("--fx", type=float, required=True)
    p.add_argument("--fy", type=float, required=True)
    p.add_argument("--cx", type=float, required=True)
    p.add_argument("--cy", type=float, required=True)
    p.add_argument("--depth-scale", type=float, default=1000.0, help="Raw depth units per metre")
    p.add_argument("--weights", default="yolov8n.pt")
    p.add_argument("--output", default="outputs")
    p.add_argument("--max-frames", type=int, default=0)
    p.add_argument("--no-yolo", action="store_true", help="Disable dynamic masking for a quick baseline test")
    p.add_argument("--no-tsdf", action="store_true")
    args = p.parse_args()

    out = Path(args.output); out.mkdir(parents=True, exist_ok=True)
    K = np.array([[args.fx, 0, args.cx], [0, args.fy, args.cy], [0, 0, 1]], dtype=np.float64)
    detector = None if args.no_yolo else DynamicObjectFilter(args.weights)
    tracker = FeatureTracker()
    mapper = None if args.no_tsdf else TSDFMapper()

    previous = None
    T_world_camera = np.eye(4, dtype=np.float64)
    trajectory = []
    tracked = 0

    for index, frame in enumerate(load_rgbd_sequence(args.association, args.depth_scale, args.max_frames)):
        mask = np.full(frame.color.shape[:2], 255, np.uint8) if detector is None else detector.make_static_mask(frame.color)
        keypoints, descriptors = tracker.extract(frame.color, mask)

        if previous is not None:
            T_current_previous, inliers = tracker.estimate_relative_pose(
                previous["keypoints"], previous["descriptors"], previous["depth"],
                keypoints, descriptors, K)
            if T_current_previous is not None:
                T_world_camera = T_world_camera @ np.linalg.inv(T_current_previous)
                tracked += 1
            else:
                print(f"Frame {index}: tracking lost; retaining previous pose")

        trajectory.append((frame.timestamp, T_world_camera.copy()))
        if mapper is not None and (index % 2 == 0):
            mapper.integrate(frame.color, frame.depth, K, T_world_camera)
        previous = {"keypoints": keypoints, "descriptors": descriptors, "depth": frame.depth}
        print(f"Frame {index:05d} | features={len(keypoints):4d} | pose_updates={tracked}")

    write_tum_trajectory(out / "trajectory_estimated.txt", trajectory)
    if mapper is not None:
        mapper.save(out / "reconstruction.ply")
    print(f"Done. Processed {len(trajectory)} frames; successful pose updates: {tracked}")
    print(f"Outputs: {out.resolve()}")

if __name__ == "__main__":
    main()
