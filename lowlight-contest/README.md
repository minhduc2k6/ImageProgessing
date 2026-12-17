# Đồ án cuộc thi XLA — tăng cường ảnh thiếu sáng

## Trạng thái hiện tại
Đang ở **bước 1/7: dựng bộ đo MLI, CI, E, AG**. Chưa có lần chạy thật nào.

Đã đọc toàn bộ PDF đề bài: **trang 3 chỉ nêu tên 4 chỉ số, KHÔNG cho công thức tính**.
Vì vậy cần hỏi thầy xin công thức/code gốc; chưa được thì dùng bộ đo giả định và ghi rõ.

Haru đã bổ sung `Math/Bai_02.pdf` — **đây là nguồn công thức thật của thầy**:
- trang 13 (slide 10): `mu = mean(f)`; quy ước f nằm trong [0, L−1], ảnh 8 bit chia 255.
- trang 15 (slide 12): `sigma^2 = mean(f^2) − mu^2` (chia MN, không chia MN−1).
- trang 17 (slide 14): `H = −sum pk log2 pk`, `pk = nk/(MN)`, L = 256 (8 bit).
- trang 20 (slide 17): `Gx = f(x,y+1)−f(x,y)`, `Gy = f(x+1,y)−f(x,y)`, cột/hàng cuối = 0,
  `G = mean(sqrt(Gx^2+Gy^2))` trên **toàn bộ M×N** điểm (kể cả hàng/cột cuối).
- trang 67 (phụ lục): code Python của thầy dùng `np.hypot(gx, gy).mean()` và chia thang cho (L−1);
  `H` không đổi khi đổi thang.

`src/metrics.py` giữ lại hàm giả định cũ và thêm `measure_teacher()` theo đúng công thức trên
(đánh dấu `# [THÊM]`, có trích dẫn trang PDF). Chạm dò: `python src/check_input.py`.

Kết quả lần chạy thật trên đúng 100 ảnh Test/Low — so với dòng Input của thầy:

| Chỉ số | Công thức Bai_02 | Thầy (Input) |
|---|---|---|
| MLI | 0,0569 ± 0,0305 | 0,0500 ± 0,0314 |
| CI | 0,0423 ± 0,0242 | 0,0443 ± 0,0286 |
| E | 4,7161 ± 0,6385 | 4,5533 ± 0,7764 |
| AG | 0,0136 ± 0,0056 | 0,0129 ± 0,0067 |

Đã thử thêm: đổi kênh (gray/R/G/B/RGB-mean), đổi cỡ ảnh (600×400, 300×200), lấy 100 ảnh đầu của Train — đều không khớp hoàn toàn. AG gần nhất (0,0136 so với 0,0129), chứng tỏ công thức gradient đã đúng dạng.

Còn cần hỏi thầy 1 điểm: Bảng 1 dùng đúng 100 ảnh `Test/Low` này không, và thầy tính 4 chỉ số trên ảnh grayscale hay trung bình 3 kênh màu?

**Quyết định của Haru (15/12):** bỏ qua câu hỏi đó, dùng công thức `Bai_02.pdf` làm thước đo và đi tiếp. Mọi kết quả ghi vào `results.csv` với ghi chú "bộ đo chưa khớp hoàn toàn Bảng 1". So sánh giữa các phiên bản của nhóm vẫn công bằng vì dùng chung một thước đo; còn so với bảng của thầy chỉ là tham khảo.

## Đã chạy baseline (15/12)
`src/enhance.py` chứa các hàm `enhance(img)`: nhận 1 ảnh BGR, trả 1 ảnh BGR.
`src/run_batch.py` gọi hàm đó cho từng ảnh trong vòng lặp (100 ảnh), lưu vào `output/<algo>/`,
đo 4 chỉ số + PSNR/SSIM rồi ghi 1 dòng vào `results.csv`.

| Thuật toán | MLI | CI | E | AG | PSNR | SSIM |
|---|---|---|---|---|---|---|
| CLAHE (LAB, clip 2.0, tile 8×8) | 0,1122 | 0,0688 | 5,4703 | 0,0285 | 11,63 | 0,4349 |
| Gamma 0,6 | 0,1579 | 0,0727 | 5,8864 | 0,0294 | 13,43 | 0,5736 |

Xem ảnh bằng mắt: `python src/make_preview.py` → `output/preview_compare.png` (3 ảnh, 3 cột Input/CLAHE/Gamma).
Gamma sáng hơn nhưng dễ ngả xanh lá và kéo nhiễu; CLAHE giữ màu tốt hơn nhưng sáng yếu hơn.
Chưa có cải tiến riêng; đây mới là điểm xuất phát.

## Dataset
- Đường dẫn thật: `C:\Users\haru\Desktop\WORK\Image Processing\LOL-v2\Real_captured`
  (có dấu cách trong `Image Processing`, và viết hoa chữ P).
- Test: `Test\Low` (100 ảnh Input) và `Test\Normal` (100 ảnh GT).
- Train: `Train\Low` và `Train\Normal`, mỗi bên 689 ảnh.
- Ảnh gốc KHÔNG được ghi đè. Kết quả lưu vào `output/<ten_thuat_toan>/`.

## Cấu trúc workspace
```
lowlight-contest/
  config.py          # đường dẫn dùng chung, chưa có thuật toán
  requirements.txt   # numpy, opencv-python, scikit-image, pandas
  results.csv        # algorithm,version,MLI,CI,E,AG,PSNR,SSIM,seed,note
  src/               # code thuật toán và bộ đo
  output/            # ảnh kết quả, chia theo tên thuật toán
  notes/             # ghi chú ablation, phản biện
```

## Về skill và coach
Ba skill `xla-coach`, `xu-ly-anh-lab`, `xla-lowlight-contest` được cài ở mức người dùng
(`C:\Users\haru\.workbuddy\skills\`), dùng được ở mọi workspace. **Không sao chép**
vào thư mục dự án này — sẽ tạo ra hai bản dễ lệch nhau. Đề bài gốc nằm trong
skill: `C:\Users\haru\.workbuddy\skills\xla-lowlight-contest\assets\CuocThi_XLA_1.pdf`.

## Quy trình 7 bước
1. Dựng bộ đo MLI, CI, E, AG  <- đang ở đây
2. Kiểm chứng bằng bảng chuẩn (Input MLI 0,0500; AWF z-bar +1,4479). Khớp mới đi tiếp.
3. Tái hiện baseline CLAHE, AGCWD, RRM, SDD.
4. Chọn hướng (Retinex / histogram-gamma / học sâu / lai) và chia việc nhóm.
5. Cải tiến riêng + ablation từng thay đổi.
6. Đánh giá trung thực: thêm PSNR/SSIM, chỉ số của GT, xem ảnh bằng mắt.
7. Chuẩn bị phản biện: giải thích bằng lời, không đọc code.
