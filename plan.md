# 🎯 Đề tài 1: Tái tạo mô hình 3D từ ảnh 2D (3D Reconstruction)

> **Hướng thực hiện:** Tái tạo tập điểm 3D từ tập ảnh xoay vòng (SFM + MVS)

---

## 📚 Giai đoạn 1: Nghiên cứu lý thuyết

### 1.1 Camera Pinhole & Phép chiếu phối cảnh 3D
- [ ] Tìm hiểu mô hình camera pinhole (intrinsic/extrinsic matrix)
- [ ] Hiểu ma trận nội tại K (focal length, principal point, skew)
- [ ] Hiểu ma trận ngoại tại [R | t] (rotation + translation)
- [ ] Nắm phép chiếu phối cảnh: X_2d = K · [R | t] · X_3d
- [ ] Tìm hiểu distortion (radial, tangential)

### 1.2 Structure from Motion (SfM)
- [ ] Hiểu pipeline SfM tổng quát
- [ ] Feature detection & matching: SIFT, ORB, SuperPoint
- [ ] Epipolar geometry: Essential Matrix, Fundamental Matrix
- [ ] Pose estimation: PnP, DLT
- [ ] Bundle Adjustment (tối ưu hóa toàn cục)
- [ ] Incremental SfM vs Global SfM

### 1.3 Multi-View Stereo (MVS)
- [ ] Hiểu pipeline MVS
- [ ] Dense matching: depth map estimation
- [ ] Depth map fusion
- [ ] Point cloud generation
- [ ] Mesh reconstruction (Poisson, Delaunay)

---

## 🛠️ Giai đoạn 2: Chuẩn bị môi trường & dữ liệu

### 2.1 Cài đặt môi trường
- [ ] Cài Python 3.9+, pip/conda
- [ ] Cài các thư viện cần thiết:
  ```
  opencv-python
  numpy
  scipy
  matplotlib
  open3d
  pycolmap (hoặc COLMAP CLI)
  ```
- [ ] (Tuỳ chọn) Cài COLMAP binary
- [ ] (Nâng cao) Cài PyTorch cho NeRF/Deep Learning

### 2.2 Thu thập dữ liệu
- [ ] Chụp ảnh xoay vòng của đối tượng **mouse** (chuột máy tính)
  - Ít nhất 30–50 ảnh từ nhiều góc độ
  - Đảm bảo overlap ~60–80% giữa các ảnh liên tiếp
  - Ánh sáng đủ, nền đồng nhất (nên dùng nền trắng/xanh)
  - Tránh bề mặt phản chiếu mạnh
- [ ] Tổ chức thư mục dữ liệu:
  ```
  data/
  └── mouse/
      ├── images/        ← ảnh gốc
      ├── sparse/        ← kết quả SfM
      └── dense/         ← kết quả MVS
  ```

---

## 💻 Giai đoạn 3: Lập trình Python

### 3.1 Pipeline SfM (tự cài đặt hoặc dùng COLMAP)

#### Tùy chọn A: Dùng COLMAP (khuyến nghị cho SfM + MVS)
- [ ] Gọi COLMAP qua Python subprocess hoặc pycolmap
- [ ] Automatic Reconstructor: feature extraction → matching → mapping
- [ ] Export sparse point cloud (.ply)
- [ ] Dense reconstruction: MVS stereo → fusion

#### Tùy chọn B: Tự cài đặt bằng OpenCV
- [ ] `feature_extraction.py` – SIFT/ORB feature detection
- [ ] `feature_matching.py` – BFMatcher / FLANN matching
- [ ] `pose_estimation.py` – Essential Matrix → R, t
- [ ] `triangulation.py` – DLT triangulation → 3D points
- [ ] `bundle_adjustment.py` – scipy.optimize least squares
- [ ] `visualization.py` – hiển thị point cloud với Open3D

### 3.2 Cấu trúc code gợi ý
```
src/
├── feature_extraction.py
├── feature_matching.py
├── camera_pose.py
├── triangulation.py
├── bundle_adjustment.py
├── point_cloud.py
├── visualization.py
└── main.py
```

### 3.3 Kết quả đầu ra cần đạt
- [ ] Sparse point cloud (.ply hoặc .pcd)
- [ ] Dense point cloud (nếu dùng MVS)
- [ ] Ảnh minh hoạ camera poses
- [ ] Visualization 3D tương tác (Open3D viewer)

---

## 🚀 Giai đoạn 4: Nâng cao (AI)

### 4.1 NeRF (Neural Radiance Fields)
- [ ] Tìm hiểu NeRF gốc (Mildenhall et al. 2020)
- [ ] Dùng framework có sẵn: `nerfstudio` hoặc `instant-ngp`
- [ ] Chuẩn bị dữ liệu đúng format (transforms.json)
- [ ] Train NeRF trên tập ảnh mouse
- [ ] Render video novel views

### 4.2 COLMAP + Deep Learning
- [ ] Thay SIFT bằng SuperPoint (deep feature)
- [ ] Thay brute-force matching bằng SuperGlue / LightGlue
- [ ] Kết hợp với MVSNet hoặc DepthAnything cho dense depth
- [ ] So sánh kết quả với pipeline truyền thống

---

## 📊 Giai đoạn 5: Đánh giá & báo cáo

### 5.1 Đánh giá kết quả
- [ ] Đánh giá chất lượng point cloud (density, noise)
- [ ] So sánh sparse vs dense reconstruction
- [ ] (Nếu có ground truth) Tính Chamfer Distance

### 5.2 Báo cáo
- [ ] Viết báo cáo bao gồm:
  - Lý thuyết tổng quan
  - Mô tả pipeline đã cài đặt
  - Kết quả thực nghiệm (hình ảnh, số liệu)
  - Nhận xét & hướng cải thiện
- [ ] Chuẩn bị slide thuyết trình
- [ ] Demo video reconstruction

---

## 🗓️ Gợi ý lịch trình

| Tuần | Nội dung |
|------|----------|
| 1–2  | Nghiên cứu lý thuyết (Camera, SfM, MVS) |
| 3    | Cài môi trường, thu thập dữ liệu mouse |
| 4–5  | Lập trình pipeline SfM (COLMAP hoặc OpenCV) |
| 6    | Dense reconstruction + Visualization |
| 7    | (Nâng cao) NeRF / Deep Learning |
| 8    | Đánh giá, viết báo cáo, làm slide |

---

## 📎 Tài nguyên tham khảo

- **COLMAP**: https://colmap.github.io/
- **Open3D**: http://www.open3d.org/
- **NeRF gốc**: https://arxiv.org/abs/2003.08934
- **Nerfstudio**: https://docs.nerf.studio/
- **Instant-NGP**: https://github.com/NVlabs/instant-ngp
- **SuperPoint + SuperGlue**: https://github.com/magicleap/SuperGluePretrainedNetwork
- **LightGlue**: https://github.com/cvg/LightGlue
- **Sách**: Multiple View Geometry in Computer Vision (Hartley & Zisserman)
