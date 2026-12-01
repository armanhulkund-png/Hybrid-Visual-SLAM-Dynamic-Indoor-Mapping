"""TUM trajectory writer and basic pose helpers."""
import numpy as np
from scipy.spatial.transform import Rotation

def write_tum_trajectory(path, entries):
    with open(path, "w", encoding="utf-8") as f:
        for timestamp, T in entries:
            q = Rotation.from_matrix(T[:3, :3]).as_quat()  # x y z w
            x, y, z = T[:3, 3]
            f.write(f"{timestamp:.6f} {x:.9f} {y:.9f} {z:.9f} {q[0]:.9f} {q[1]:.9f} {q[2]:.9f} {q[3]:.9f}\n")
