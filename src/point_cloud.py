import open3d as o3d
import numpy as np

def generate_point_cloud(points_3d, colors=None):
    """
    Generate an Open3D point cloud object from 3D points and optional colors.
    """
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(points_3d)
    
    if colors is not None:
        pcd.colors = o3d.utility.Vector3dVector(colors / 255.0)
        
    return pcd

def save_point_cloud(pcd, filepath):
    """
    Save the point cloud to a file (.ply).
    """
    o3d.io.write_point_cloud(filepath, pcd)
    print(f"Point cloud saved to {filepath}")
    
def load_point_cloud(filepath):
    """
    Load a point cloud from a file.
    """
    return o3d.io.read_point_cloud(filepath)
