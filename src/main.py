import os
import cv2
import numpy as np
import glob
from feature_extraction import extract_features
from feature_matching import match_features
from camera_pose import estimate_camera_pose
from triangulation import triangulate_points
from point_cloud import generate_point_cloud, save_point_cloud
from visualization import visualize_point_cloud

def main():
    image_dir = "../data/mouse/images"
    image_files = sorted(glob.glob(os.path.join(image_dir, "*.jpg")) + glob.glob(os.path.join(image_dir, "*.png")))
    
    if len(image_files) < 2:
        print("Need at least 2 images for reconstruction.")
        return
        
    print(f"Found {len(image_files)} images. Reconstructing from first 2 for demonstration.")
    img1_path = image_files[0]
    img2_path = image_files[1]
    
    # 1. Feature Extraction
    print("Extracting features...")
    img1, gray1, kp1, desc1 = extract_features(img1_path)
    img2, gray2, kp2, desc2 = extract_features(img2_path)
    
    # 2. Feature Matching
    print("Matching features...")
    matches = match_features(desc1, desc2)
    print(f"Found {len(matches)} good matches.")
    
    if len(matches) < 8:
        print("Not enough matches to compute pose.")
        return
        
    pts1 = np.float32([kp1[m.queryIdx].pt for m in matches])
    pts2 = np.float32([kp2[m.trainIdx].pt for m in matches])
    
    # Intrinsic Matrix (Example placeholder, ideally read from camera calibration)
    h, w = gray1.shape
    focal_length = max(w, h)
    K = np.array([[focal_length, 0, w/2],
                  [0, focal_length, h/2],
                  [0, 0, 1]], dtype=np.float64)
                  
    # 3. Pose Estimation
    print("Estimating camera pose...")
    R, t, mask = estimate_camera_pose(pts1, pts2, K)
    
    if R is None:
        print("Failed to estimate camera pose.")
        return
        
    # Keep only inlier matches
    pts1 = pts1[mask.ravel() == 1]
    pts2 = pts2[mask.ravel() == 1]
    
    # 4. Triangulation
    print("Triangulating points...")
    P1 = K @ np.hstack((np.eye(3), np.zeros((3, 1))))
    P2 = K @ np.hstack((R, t))
    points_3d = triangulate_points(P1, P2, pts1, pts2)
    
    # Collect colors from image 1
    colors = []
    for pt in pts1:
        x, y = map(int, pt)
        colors.append(img1[y, x][::-1]) # BGR to RGB
    colors = np.array(colors)
    
    # 5. Point Cloud Generation
    print("Generating point cloud...")
    pcd = generate_point_cloud(points_3d, colors)
    
    output_path = "../data/mouse/sparse/reconstruction.ply"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    save_point_cloud(pcd, output_path)
    
    # 6. Visualization
    print("Visualizing...")
    visualize_point_cloud(pcd)

if __name__ == "__main__":
    main()
