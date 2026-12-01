# Running the reference implementation

This is a starter/reference implementation based on the software pipeline described in the project report. It is not the original experimental implementation and does not reproduce the reported metrics.

## 1. Environment

Use Python 3.10 or 3.11 in a virtual environment. From the repository root:

```bash
python -m venv .venv
# Windows PowerShell
.venv\\Scripts\\Activate.ps1
# Linux/macOS
# source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Ultralytics downloads `yolov8n.pt` on first use if the machine has internet access. You may pass a local weights path with `--weights`.

## 2. Dataset layout

Prepare a TUM-style directory. The association file has four columns per row:

```text
rgb_timestamp rgb_relative_path depth_timestamp depth_relative_path
```

Example:

```text
0.000000 rgb/000000.png 0.000000 depth/000000.png
0.033333 rgb/000001.png 0.033333 depth/000001.png
```

The RGB and depth paths are resolved relative to the association file. Depth images should be 16-bit integer images. Set `--depth-scale 1000` when raw values represent millimetres (1000 units per metre); use the scale appropriate to your dataset.

## 3. Run

Replace the camera values below with the intrinsics for the exact sequence:

```bash
python run_slam.py --association "D:/dataset/sequence/associations.txt" --fx 615 --fy 615 --cx 320 --cy 240 --depth-scale 1000 --output outputs/sequence1
```

For a quick test without YOLO:

```bash
python run_slam.py --association "D:/dataset/sequence/associations.txt" --fx 615 --fy 615 --cx 320 --cy 240 --no-yolo --output outputs/test
```

## 4. Outputs

- `trajectory_estimated.txt`: estimated camera trajectory in TUM format.
- `reconstruction.ply`: TSDF-extracted point cloud, unless `--no-tsdf` is used.

## 5. Current limitations

The baseline uses ORB features rather than ALIKE and does not yet include GTSAM pose-graph optimization, local bundle adjustment, or loop closure. It is intended as an executable starting point for the repository, not as a reproduction of the report's complete hybrid SLAM system. Tracking may fail on low-texture scenes, large motion, poor depth, or strong occlusion. Verify camera intrinsics, depth scale, and coordinate conventions before interpreting results.
