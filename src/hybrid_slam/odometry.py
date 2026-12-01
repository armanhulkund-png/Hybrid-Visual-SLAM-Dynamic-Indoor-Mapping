"""RGB-D visual odometry baseline: feature matching + 3D-to-2D PnP-RANSAC.

This runnable baseline uses OpenCV ORB descriptors. The project report describes
ALIKE; an ALIKE adapter can replace FeatureTracker without changing the dataset,
pose, or mapping interfaces. This baseline is not claimed to reproduce the reported
experimental implementation or metrics.
"""
import cv2
import numpy as np

class FeatureTracker:
    def __init__(self, max_features=2500):
        self.detector = cv2.ORB_create(nfeatures=max_features)
        self.matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=False)

    def extract(self, image, mask):
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        return self.detector.detectAndCompute(gray, mask)

    def estimate_relative_pose(self, prev_kp, prev_desc, prev_depth, curr_kp, curr_desc, K, depth_scale=1.0):
        """Return T_current_from_previous and inlier count; None if tracking fails."""
        if prev_desc is None or curr_desc is None:
            return None, 0
        pairs = self.matcher.knnMatch(prev_desc, curr_desc, k=2)
        good = [m for pair in pairs if len(pair) == 2 for m, n in [pair] if m.distance < 0.75 * n.distance]
        if len(good) < 8:
            return None, 0
        obj, img = [], []
        h, w = prev_depth.shape
        for m in good:
            u, v = prev_kp[m.queryIdx].pt
            x, y = int(round(u)), int(round(v))
            if x < 0 or y < 0 or x >= w or y >= h:
                continue
            z = float(prev_depth[y, x])
            if not np.isfinite(z) or z <= 0.1 or z > 8.0:
                continue
            obj.append([(u - K[0, 2]) * z / K[0, 0], (v - K[1, 2]) * z / K[1, 1], z])
            img.append(curr_kp[m.trainIdx].pt)
        if len(obj) < 6:
            return None, 0
        obj = np.asarray(obj, np.float32)
        img = np.asarray(img, np.float32)
        ok, rvec, tvec, inliers = cv2.solvePnPRansac(
            obj, img, K, None, iterationsCount=150, reprojectionError=3.0,
            confidence=0.99, flags=cv2.SOLVEPNP_ITERATIVE)
        if not ok or inliers is None or len(inliers) < 6:
            return None, 0
        R, _ = cv2.Rodrigues(rvec)
        T = np.eye(4, dtype=np.float64)
        T[:3, :3], T[:3, 3] = R, tvec.reshape(3)
        return T, int(len(inliers))
