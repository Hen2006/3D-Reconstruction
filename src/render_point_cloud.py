import open3d as o3d
import os

def main():
    print("--- 3D POINT CLOUD VIEWER ---")
    
    # Tự động trỏ đường dẫn đến file fused.ply trong thư mục data/ketqua
    script_dir = os.path.dirname(os.path.abspath(__file__))
    ply_path = os.path.join(script_dir, "..", "data", "ketqua", "fused.ply")
    
    if not os.path.exists(ply_path):
        print(f"ERROR: File not found at {ply_path}")
        return

    print(f"Loading data from {ply_path}...")
    pcd = o3d.io.read_point_cloud(ply_path)
    
    if pcd.is_empty():
        print("ERROR: Point cloud is empty or corrupted.")
        return
        
    print(f"SUCCESS! Loaded {len(pcd.points)} points.")
    print("TIP: Left click to ROTATE, scroll to ZOOM.")
    
    # Hiển thị cửa sổ 3D
    o3d.visualization.draw_geometries(
        [pcd], 
        window_name="3D Point Cloud Viewer (SFM/MVS)",
        width=1024, 
        height=768,
        point_show_normal=False
    )

if __name__ == "__main__":
    main()
