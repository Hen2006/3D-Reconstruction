import open3d as o3d

def visualize_point_cloud(point_cloud):
    """
    Visualize an Open3D point cloud interactively.
    """
    if isinstance(point_cloud, str):
        pcd = o3d.io.read_point_cloud(point_cloud)
    else:
        pcd = point_cloud
        
    o3d.visualization.draw_geometries([pcd], window_name="3D Reconstruction",
                                      width=800, height=600,
                                      left=50, top=50,
                                      point_show_normal=False)
