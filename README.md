# Đề Tài 2: 3D Reconstruction bằng COLMAP
**Sinh viên thực hiện:** [Tên của bạn]
**Mục tiêu:** Tái tạo tập điểm 3D (Point Cloud) từ bộ ảnh 2D tĩnh xoay vòng quanh vật thể.

---

## 📂 Cấu trúc thư mục dự án
Cấu trúc dự án gồm có:
- `data/dinoRing.zip`: Dataset ảnh đầu vào (Tập ảnh Khủng long) dùng để nội suy 3D.
- `data/ketqua/`: Chứa file kết quả đầu ra tải về từ máy chủ (tập điểm `fused.ply`).
- `src/`: Chứa mã nguồn Python do nhóm tự lập trình để phục vụ chấm điểm.
    - `render_point_cloud.py`: Đọc và tương tác với Tập điểm 3D (Point Cloud).
- `requirements.txt`: Các thư viện cần thiết.

---

## 🚀 HƯỚNG DẪN SỬ DỤNG

Dự án này được chia làm 2 giai đoạn: **Xử lý thuật toán (Google Colab)** và **Trực quan hóa kết quả (Máy tính Local)**.

### PHẦN 1: TẠO TẬP ĐIỂM BẰNG COLMAP (TRÊN MÁY CHỦ GOOGLE COLAB)
Để quá trình chạy mượt mà và không gặp lỗi thiếu thư viện C++ (CUDA), toàn bộ quá trình tạo Point Cloud (SFM/MVS) được tự động hóa trên GPU T4 của Google Colab.

1. Truy cập [Google Colab](https://colab.research.google.com/drive/1XAPNF6-9tcfss6cxy0KUlfHAZqYNhMEZ?usp=sharing), chọn Runtime -> **T4 GPU**.
2. Dán khối mã Python dưới đây vào và nhấn Play. Script sẽ tự động: Cài thư viện -> Tải ảnh Khủng long (hoặc ảnh tuỳ chọn) -> Chạy Colmap tạo Point Cloud -> Tự động tải về máy file kết quả.

```python
#("=== 1. CÀI ĐẶT THƯ VIỆN & BIÊN DỊCH COLMAP ===")
import os

%cd /content

!sudo apt-get update -y
!sudo apt-get install -y cmake make git xorg-dev libgl1-mesa-dev libglew-dev libsqlite3-dev libboost-all-dev libfreeimage-dev libmetis-dev libfftw3-dev libgflags-dev libgoogle-glog-dev liblz4-dev libsuitesparse-dev libceres-dev ninja-build build-essential libopenimageio-dev libopenexr-dev openimageio-tools libcgal-dev libopencv-dev

!rm -rf colmap
!git clone https://github.com/colmap/colmap.git
%cd colmap
!mkdir build
%cd build
!cmake .. -GNinja -DCMAKE_CUDA_ARCHITECTURES=75 -DGUI_ENABLED=OFF -DTESTS_ENABLED=OFF
!ninja
!sudo ninja install

#("=== 2. TẢI ẢNH VÀ QUÉT ĐIỂM 3D (BẬT CHẾ ĐỘ MVS) ===")
%cd /content
!rm -rf object_images output_full
!mkdir -p output_full
!wget -q https://vision.middlebury.edu/mview/data/data/dinoRing.zip
!unzip -q -o dinoRing.zip -d object_images

# Lưu ý: Tham số --dense 1 đã được bật để tạo Point Cloud đặc ruột
# Gọi colmap bằng đường dẫn đầy đủ của nó (sử dụng đường dẫn cài đặt)
!/usr/local/bin/colmap automatic_reconstructor \
    --workspace_path /content/output_full \
    --image_path /content/object_images \
    --data_type individual \
    --quality high \
    --single_camera 1 \
    --dense 1

#3. TẢI TẬP ĐIỂM VỀ MÁY (fused.ply)
#sử dụng hàm tự động tải
from google.colab import files
if os.path.exists('/content/output_full/dense/0/fused.ply'):
    files.download('/content/output_full/dense/0/fused.ply')
    print("✅ ĐÃ TÌM THẤY VÀ ĐANG TẢI VỀ MÁY!")
else:
    print("❌ LỖI KHÔNG TẠO ĐƯỢC MVS POINT CLOUD!")
#Hoặc vào đường dẫn để tải trực tiếp về
'/content/output_full/dense/0/fused.ply'
```
*(Kết quả tải về: `fused.ply`. Hãy copy vào thư mục `data/ketqua/`)*

---

### PHẦN 2: CHẠY KIỂM THỬ TRÊN MÁY TÍNH CÁ NHÂN
Sau khi có file `fused.ply` nằm trong thư mục `data/ketqua`, Thầy/Cô có thể chạy kịch bản báo cáo sau:

**A. Cài đặt thư viện Python (Chỉ làm 1 lần)**
Mở Terminal tại thư mục gốc của dự án và chạy:
```bash
pip install numpy open3d
```

**B. Hiển thị tập điểm 3D (Point Cloud từ Colmap MVS)**
Dùng chuột trái để xoay không gian 3D, chuột giữa để thu phóng.
```bash
python src/render_point_cloud.py
```

---
**=> KẾT LUẬN:** Nhóm đã hoàn thành yêu cầu cơ bản: Trích xuất Tập điểm 3D (Colmap SFM/MVS). Dữ liệu tính toán khổng lồ được xử lý bằng Cloud Computing, và viết mã hiển thị tự động bằng Python cục bộ, vì máy tính cá nhân không thể chạy trực tiếp được colmap và một số vấn đề khi sử dụng máy ảo gg colab nên sản phẩm còn nhiều hạn chế.