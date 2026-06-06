import cv2
import numpy as np

def estimate_camera_pose(pts1, pts2, K):
    """
    Estimate relative camera pose based on matched points and intrinsic matrix K.
    Returns Rotation Matrix R and translation vector t.
    """
    E, mask = cv2.findEssentialMat(
        pts1, pts2, K, 
        method=cv2.RANSAC, 
        prob=0.999, 
        threshold=1.0
    )
    
    if E is None:
        return None, None, None
        
    pts1_inliers = pts1[mask.ravel() == 1]
    pts2_inliers = pts2[mask.ravel() == 1]
    
    retval, R, t, mask_pose = cv2.recoverPose(E, pts1_inliers, pts2_inliers, K)
    
    return R, t, mask_pose
