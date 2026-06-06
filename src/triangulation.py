import cv2
import numpy as np

def triangulate_points(P1, P2, pts1, pts2):
    """
    Triangulates 3D points from 2D correspondences and projection matrices.
    Returns array of 3D points with shape (N, 3).
    """
    if len(pts1) == 0 or len(pts2) == 0:
        return np.empty((0,3))
        
    pts1_t = pts1.T
    pts2_t = pts2.T
    
    points_4d = cv2.triangulatePoints(P1, P2, pts1_t, pts2_t)
    
    # Convert from homogeneous to 3D coordinates
    points_3d = points_4d[:3, :] / points_4d[3, :]
    
    return points_3d.T
