"""Open3D TSDF integration and point-cloud export."""
import numpy as np

class TSDFMapper:
    def __init__(self, voxel_length=0.03, sdf_trunc=0.08, depth_trunc=4.0):
        try:
            import open3d as o3d
        except ImportError as exc:
            raise ImportError("Install open3d: pip install open3d") from exc
        self.o3d = o3d
        self.volume = o3d.pipelines.integration.ScalableTSDFVolume(
            voxel_length=voxel_length, sdf_trunc=sdf_trunc,
            color_type=o3d.pipelines.integration.TSDFVolumeColorType.RGB8)
        self.depth_trunc = depth_trunc

    def integrate(self, bgr, depth_m, K, T_world_camera):
        o3d = self.o3d
        color = o3d.geometry.Image(bgr[:, :, ::-1].copy())
        depth_u16 = np.clip(depth_m * 1000.0, 0, 65535).astype(np.uint16)
        depth = o3d.geometry.Image(depth_u16)
        rgbd = o3d.geometry.RGBDImage.create_from_color_and_depth(
            color, depth, depth_scale=1000.0, depth_trunc=self.depth_trunc,
            convert_rgb_to_intensity=False)
        h, w = depth_m.shape
        intrinsic = o3d.camera.PinholeCameraIntrinsic(w, h, K[0, 0], K[1, 1], K[0, 2], K[1, 2])
        self.volume.integrate(rgbd, intrinsic, np.linalg.inv(T_world_camera))

    def save(self, output_path):
        cloud = self.volume.extract_point_cloud()
        self.o3d.io.write_point_cloud(str(output_path), cloud)
