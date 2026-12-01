"""Read TUM-style RGB-D association files and synchronized image pairs."""
from dataclasses import dataclass
from pathlib import Path
import cv2

@dataclass
class RGBDFrame:
    timestamp: float
    rgb_path: Path
    depth_path: Path
    color: object
    depth: object


def read_associations(path):
    """Each non-comment line: rgb_timestamp rgb_file depth_timestamp depth_file."""
    root = Path(path).resolve().parent
    rows = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) != 4:
                raise ValueError(f"Invalid association at line {line_no}: {line}")
            rgb_ts, rgb_file, depth_ts, depth_file = parts
            rows.append((float(rgb_ts), root / rgb_file, float(depth_ts), root / depth_file))
    return rows


def load_rgbd_sequence(association_file, depth_scale=1000.0, max_frames=0):
    """Yield decoded BGR images and depth in metres. depth_scale=1000 for mm data."""
    rows = read_associations(association_file)
    if max_frames > 0:
        rows = rows[:max_frames]
    for rgb_ts, rgb_path, depth_ts, depth_path in rows:
        color = cv2.imread(str(rgb_path), cv2.IMREAD_COLOR)
        depth_raw = cv2.imread(str(depth_path), cv2.IMREAD_UNCHANGED)
        if color is None or depth_raw is None:
            print(f"Skipping unreadable pair: {rgb_path} | {depth_path}")
            continue
        if color.shape[:2] != depth_raw.shape[:2]:
            depth_raw = cv2.resize(depth_raw, (color.shape[1], color.shape[0]), interpolation=cv2.INTER_NEAREST)
        depth = depth_raw.astype("float32") / float(depth_scale)
        yield RGBDFrame(rgb_ts, rgb_path, depth_path, color, depth)
