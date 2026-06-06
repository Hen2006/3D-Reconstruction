import numpy as np
from scipy.optimize import least_squares
import cv2

def project_points(points_3d, camera_params, K):
    """
    Project 3D points into 2D using camera parameters (rvec, tvec).
    """
    points_2d = []
    for point, params in zip(points_3d, camera_params):
        rvec = params[:3]
        tvec = params[3:6]
        proj_pt, _ = cv2.projectPoints(point.reshape(1, 1, 3), rvec, tvec, K, np.zeros((4, 1)))
        points_2d.append(proj_pt.ravel())
    return np.array(points_2d)

def bundle_adjustment_fun(params, n_cameras, n_points, camera_indices, point_indices, points_2d, K):
    """
    Compute residuals.
    `params` contains camera parameters and 3D coordinates.
    """
    camera_params = params[:n_cameras * 6].reshape((n_cameras, 6))
    points_3d = params[n_cameras * 6:].reshape((n_points, 3))
    
    points_proj = project_points(points_3d[point_indices], camera_params[camera_indices], K)
    return (points_proj - points_2d).ravel()

def bundle_adjustment(camera_params, points_3d, camera_indices, point_indices, points_2d, K):
    """
    Perform Bundle Adjustment using scipy least_squares.
    """
    n_cameras = camera_params.shape[0]
    n_points = points_3d.shape[0]
    
    x0 = np.hstack((camera_params.ravel(), points_3d.ravel()))
    
    res = least_squares(
        bundle_adjustment_fun, 
        x0, 
        verbose=1, 
        x_scale='jac', 
        ftol=1e-4, method='trf',
        args=(n_cameras, n_points, camera_indices, point_indices, points_2d, K)
    )
    
    optimized_params = res.x
    opt_camera_params = optimized_params[:n_cameras * 6].reshape((n_cameras, 6))
    opt_points_3d = optimized_params[n_cameras * 6:].reshape((n_points, 3))
    
    return opt_camera_params, opt_points_3d
