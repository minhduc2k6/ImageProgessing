<!-- Page 1 -->

XỬ LÝ ẢNH SỐ | Bài 0

# Giới thiệumôn học

### Mục tiêu, lộ trình, ứng dụng, công cụ và cách

### đánh giá

TS. Đinh Phú Hùng Bộ môn Mạng và An toàn thông tin | Trường Đại học Thủy lợi hungdp@tlu.edu.vn | Năm học 2026–2027

![page 1](pdfimg_Bai_00/image-001.png)


<!-- Page 2 -->

### Nội dung bài giảng

1 Vì sao môn học này cần thiết?

2 Mục tiêu và lộ trình

3 Ứng dụng thực tế

4 Công cụ

5 Đánh giá và tổng kết

6 Phụ lục

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 1 / 29

![page 2](pdfimg_Bai_00/image-002.png)


<!-- Page 3 -->

### Kế hoạch bài giảng 1 tiết: tiết 1 của học phần

Mục Nội dung

1 Vì sao cần học: ảnh trong đời sống, ba mức xử lý từ ảnh đến quyết định 2 Mục tiêu học phần, lộ trình bài 0–9, kế hoạch 45 tiết 3 Ứng dụng tiêu biểu: y tế (ảnh đáy mắt), an ninh thông tin (giấu tin) 4 Công cụ: Python/OpenCV và MATLAB 5 Cách đánh giá, kiểm tra giữa kỳ, hỏi nhanh, tóm tắt, bài tập chuẩn bị bài sau 6 Phụ lục

Mục 6 Phụ lục gồm các phần sinh viên tự học

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 2 / 29

![page 3](pdfimg_Bai_00/image-003.png)


<!-- Page 4 -->

1

# Vì sao môn học này cần

# thiết?

Ảnh quanh ta, xử lý ảnh làm được gì?


<!-- Page 5 -->

## Ảnh có ở khắp nơi Động lực

Y tế: đáy mắt Y tế: cắt lớp CT Thiên văn

Vũ trụ, công nghiệp Đếm vật thể Văn bản

Hình 1. Một số lĩnh vực dùng xử lý ảnh số (hình thật từ bộ ảnh mẫu). ■ Y tế: chẩn đoán từ X quang, CT, ảnh đáy mắt.

■ Khoa học: thiên văn, viễn thám, hiển vi. ■ Công nghiệp: kiểm tra chất lượng, đếm, đo. ■ An toàn thông tin: giấu tin, thuỷ vân, xác thực. ■ Đời sống: Tự động cải thiện ảnh chụp bằng điện thoại, nhận diện khuôn mặt trong ảnh và chuyển chữ trong ảnh chụp thành văn bản có thể sao chép (OCR).

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 3 / 29

![page 5](pdfimg_Bai_00/image-004.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 6 -->

## Một ảnh, nhiều mức câu hỏi Từ ảnh đến quyết định

Ảnh vào thiếu sáng, nhiễu Mức thấp ảnh → ảnh Mức trung ảnh → vùng Mức cao vùng → kết luận

giảm sáng, cộng nhiễu Gauss lọc trung vị, giãn tương phản trừ nền, ngưỡng Otsu, lấp lỗ gán nhãn vùng liên thông, đếm

Câu hỏi: trong ảnh có bao nhiêu đồng xu? Mức thấp: đầu vào và đầu ra đều là ảnh (khử nhiễu, tăng tương phản). Mức trung: đầu ra là thuộc tính (biên, vùng, số đo). Mức cao: đầu ra là ý nghĩa (nhận dạng, đếm, kết luận).

Hình 2. Ảnh đồng xu thiếu sáng và nhiễu qua ba mức xử lý, kết quả đếm được 24 đồng xu (kiểm tra bằng mắt: 4 hàng × 6).

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 4 / 29

![page 6](pdfimg_Bai_00/image-005.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 7 -->

2

# Mục tiêu và lộ trình

Học gì, theo thứ tự nào, mỗi bài học ra sao


<!-- Page 8 -->

## Mục tiêu học phần Nội dung, chuẩn đầu ra

Học phần trang bị nền tảng lý thuyết và kỹ năng thực hành về xử lý ảnh số, gồm: 1. Cơ sở ảnh số: mô hình hình thành ảnh, lấy mẫu, lượng tử hoá và các kiểu biểu diễn. 2. Tăng cường ảnh: biến đổi mức xám, histogram, lọc trong miền không gian. 3. Miền tần số: biến đổi Fourier và lọc tần số. 4. Phân tích ảnh: phát hiện biên. 5. Nén ảnh: cơ sở lý thuyết thông tin, mã hoá entropy và chuẩn JPEG. Tự học, mở rộng: khôi phục ảnh, ảnh màu, wavelet, hình thái học, phân vùng, trích chọn đặc trưng, phân loại mẫu. Chuẩn đầu ra học phần

Sau học phần, sinh viên có khả năng: ■ Giải thích mô hình ảnh số, quá trình lấy mẫu và lượng tử hoá. ■ Áp dụng biến đổi điểm, lọc không gian và lọc tần số để cải thiện chất lượng ảnh. ■ Phân tích đặc điểm bài toán và lựa chọn phương pháp xử lý thích hợp. ■ Đánh giá kết quả bằng độ đo định lượng (MSE, PSNR) và cài đặt thuật toán bằng Python/OpenCV.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 5 / 29

![page 8](pdfimg_Bai_00/image-006.png)


<!-- Page 9 -->

## Lộ trình học phần Bản đồ 17 bài

Bài 0 Giới thiệu Bài 1 Tổng quan Bài 2 Biến đổi điểm Bài 3 Tuyến tính từng phần Bài 4 Histogram

Bài 5 Lọc không gian Bài 6 Phát hiện biên Bài 7 Biến đổi Fourier Bài 8 Lọc tần số Bài 9 Nén ảnh

Bài 10 Khôi phục ảnh Bài 11 Xử lý ảnh màu Bài 12 Wavelet Bài 13 Hình thái học Bài 14 Phân vùng ảnh Bài 15 Trích chọn đặc trưng Bài 16 Phân loại mẫu Học trên lớp: bài 0–9 (45 tiết)

Tự học, đề tài mở rộng: bài 10–16 nguồn đề tài thuyết trình giữa kỳ

Nền tảng Không gian Tần số, wavelet Nén ảnh Khôi phục, màu Phân tích

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 6 / 29

![page 9](pdfimg_Bai_00/image-007.png)


<!-- Page 10 -->

# Nội dung chi tiết các bài giảng trên lớp Bài 0–9

Bài Tên bài Nội dung chính

0 Giới thiệu môn học Mục tiêu, ứng dụng, công cụ 1 Tổng quan Ảnh số, lấy mẫu, lượng tử hoá, khoảng cách 2 Biến đổi điểm cơ bản Âm bản, logarit, luỹ thừa (gamma) 3 Tuyến tính từng phần Kéo giãn, cắt mức, mặt phẳng bit 4 Xử lý histogram Cân bằng, so khớp, cục bộ (CLAHE) 5 Lọc ảnh không gian Tích chập, trung bình, Gauss, trung vị 6 Phát hiện biên Gradient, Sobel, Laplace, LoG, Canny 7 Biến đổi Fourier DFT 2D, phổ biên độ, pha 8 Lọc tần số Thông thấp/cao, Butterworth, notch 9 Nén ảnh Entropy, Huffman, RLE, DCT, JPEG

Tổng số 45 tiết. Bao gồm Lý thuyết, ôn tập, bài tập, kiểm tra giữa kỳ.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 7 / 29

![page 10](pdfimg_Bai_00/image-008.png)


<!-- Page 11 -->

## Kế hoạch 45 tiết 15 buổi × 3 tiết

Buổi Tiết Nội dung

1 1–3 Bài 0 Giới thiệu môn học (tiết 1), Bài 1 Tổng quan về xử lý ảnh (tiết 1–2 của bài) 2 4–6 Bài 1 (tiết 3–4 của bài), Bài 2 Biến đổi điểm ảnh cơ bản (tiết 1) 3 7–9 Bài 2 (tiết 2–4 của bài) 4 10–12 Bài 3 Biến đổi tuyến tính từng phần (3 tiết) 5 13–15 Bài 4 Xử lý histogram (tiết 1–3 của bài) 6 16–18 Bài 4 (tiết 4), Bài 5 Lọc ảnh trong miền không gian (tiết 1–2 của bài) 7 19–21 Bài 5 (tiết 3–4 của bài), tiết 21: Ôn tập giữa kỳ (bài 1–5) 8 22–24 Kiểm tra giữa kỳ: tự luận hoặc thuyết trình 9 25–27 Bài 6 Phát hiện biên (tiết 1–3 của bài) 10 28–30 Bài 6 (tiết 4), Bài 7 Biến đổi Fourier (tiết 1–2 của bài) 11 31–33 Bài 7 (tiết 3–4 của bài), Bài 8 Lọc trong miền tần số (tiết 1 của bài) 12 34–36 Bài 8 (tiết 2–3 của bài), tiết 36: Bài tập Fourier và lọc tần số 13 37–39 Bài 9 Nén ảnh (tiết 1–3 của bài) 14 40–42 Bài 9 (tiết 4), tiết 41–42: Ôn tập tổng hợp 15 43–45 Ôn tập cuối kỳ, chữa đề mẫu, giải đáp

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 8 / 29

![page 11](pdfimg_Bai_00/image-009.png)


<!-- Page 12 -->

## Cấu trúc một buổi học Nhịp học và đánh giá

Trong mỗi bài giảng ■ Kế hoạch bài giảng ngay sau mục lục: tiết nào học mục nào. ■ Cuối mỗi tiết: khung tóm tắt và hỏi nhanh. ■ Cuối bài: tổng kết và bài tập. ■ Phụ lục đọc thêm: tự học, không giảng trên lớp. ■ Sau mỗi bài: sinh viên luyện tập với ma trận ảnh kích thước nhỏ. Gắn với cơ cấu điểm

■ Chuyên cần 10%: có mặt đủ các buổi. ■ Bài tập 15%: bài tập cuối mỗi bài. ■ Giữa kỳ 25%: ôn tập ở tiết 21, kiểm tra ở buổi 8 (tiết 22–24). ■ Cuối kỳ 50%: ôn tập ở tiết 43–45.

Tài liệu chính: Giáo trình Xử lý ảnh số cùng bộ slide từng bài. Danh mục sách và bài báo tham khảo ở Phụ lục.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 9 / 29

![page 12](pdfimg_Bai_00/image-010.png)


<!-- Page 13 -->

## Tự học và đề tài mở rộng: bài 10–16 Không giảng trên lớp

Bài Tên bài Nội dung chính

10 Khôi phục ảnh Mô hình suy giảm, lọc ngược, Wiener, tái tạo từ hình chiếu 11 Xử lý ảnh màu Mô hình màu RGB, HSI, CIELAB, xử lý theo kênh và vectơ 12 Wavelet DCT, giải tích đa phân giải, DWT 2D, khử nhiễu 13 Hình thái học giãn nở, co, mở, đóng, khung xương, tái tạo 14 Phân vùng ảnh Hough, Otsu, phát triển vùng, k‐means, watershed 15 Trích chọn đặc trưng Mã xích, mô‐men, GLCM, PCA, Harris, SIFT 16 Phân loại mẫu Bayes, k‐NN, mạng nơ‐ron, CNN, đánh giá

Bài 10–16 là tài liệu tự học và nguồn đề tài thuyết trình giữa kỳ (hình thức 2), mỗi bài có slide và giáo trình tương ứng trong bộ tài liệu của học phần.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 10 / 29

![page 13](pdfimg_Bai_00/image-011.png)


<!-- Page 14 -->

3

# Ứng dụng thực tế

Y tế, an ninh thông tin, viễn thám, nhận dạng, nén


<!-- Page 15 -->

## Y tế: tăng cường ảnh đáy mắt Ứng dụng y tế

Ảnh đáy mắt Kênh xanh + CLAHE Mạch máu (Frangi)

Hình 3. Ảnh đáy mắt → kênh xanh + CLAHE → làm nổi mạch máu bằng bộ lọc Frangi. ■ Tách kênh xanh lục (G). Hiển thị kênh G dưới dạng ảnh mức xám. Ở kênh này, mạch máu thường tối hơn rõ rệt so với nền xung quanh. ■ CLAHE: Tăng tương phản bằng CLAHE. Điều chỉnh độ tương phản trong từng vùng nhỏ để các mạch máu mờ dễ quan sát hơn (Bài 4). ■ Mạch máu = cấu trúc dạng đường ⇒ bộ lọc dựa trên đạo hàm bậc hai (Bài 5, 6).

Ràng buộc y khoa: không được tạo ra cấu trúc không có thật – làm sắc nét quá tay có thể sinh dương tính giả.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 11 / 29

![page 15](pdfimg_Bai_00/image-012.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 16 -->

# An ninh thông tin: giấu tin trong ảnh Steganography

Ảnh gốc Ảnh chứa tin (LSB) Điểm bị đổi (≈50%)

Hình 4. Thay bit thấp nhất (LSB) của mỗi điểm ảnh bằng bit dữ liệu: mắt không phân biệt hai ảnh.

### Số liệu thật

Ảnh 256 × 256: dung lượng giấu tối đa 65 536 bit = 8192 byte. Mỗi điểm lệch ≤ 1 mức: MSE = 0,5, PSNR = 51,1 dB. Tin khôi phục: XLA 2026 ‐ DAI HOC THUY LOI.

Vì sao mắt không thấy? Bước 1 trên 255 mức là ≈ 0,4%, nhỏ hơn ngưỡng Weber ≈ 2% (Bài 1). Nhưng máy dò bằng thống kê (histogram) vẫn phát hiện được – đề tài nghiên cứu mở.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 12 / 29

![page 16](pdfimg_Bai_00/image-013.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 17 -->

4

# Công cụ

Python/OpenCV và MATLAB


<!-- Page 18 -->

# Công cụ: Python/OpenCV và MATLAB Cùng một bài toán

Python + OpenCV

import cv2 img = cv2.imread("anh.png", 0) blur = cv2.GaussianBlur(img, (5, 5), 1.4) edge = cv2.Canny(blur, 50, 150) cv2.imwrite("bien.png", edge)

MATLAB

img = rgb2gray(imread('anh.png')); blur = imgaussfilt(img, 1.4); bw = edge(blur, 'Canny'); imwrite(bw, 'bien.png'); Python MATLAB

Chi phí miễn phí bản quyền Thư viện NumPy, OpenCV Image Processing Toolbox Triển khai ứng dụng, web nghiên cứu Chỉ số từ 0 từ 1

Môn học dùng Python/OpenCV hoặc MATLAB để minh họa. Hai bên tương ứng gần như một‐ một.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 13 / 29

![page 18](pdfimg_Bai_00/image-014.png)


<!-- Page 19 -->

5

# Đánh giá và tổng kết

Cơ cấu điểm, kiểm tra giữa kỳ, bài tập chuẩn bị


<!-- Page 20 -->

## Cách đánh giá sinh viên Cơ cấu điểm

10% 15% 25% 50% 10% Đi học đầy đủ 15% Bài tập chuyên cần 25% Kiểm tra giữa kỳ 50% Kiểm tra cuối kỳ

Chú ý: sinh viên nghỉ quá 20% tổng số tiết học sẽ bị cấm thi.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 14 / 29

![page 20](pdfimg_Bai_00/image-015.png)


<!-- Page 21 -->

## Kiểm tra giữa kỳ: hai hình thức 25% điểm, buổi 8 (tiết 22–24)

Hình thức 1: Tự luận

■ Làm 1 đề gồm 3 đến 4 bài. ■ Bài tính tay như các ví dụ trong slide, ôn tập ở tiết 21 (bài 1–5). Hình thức 2: Thuyết trình

■ Đọc báo và thuyết trình kèm code demo. ■ Mỗi nhóm không quá 4 bạn, mỗi bạn có công việc cụ thể.

Chọn đề tài thuyết trình: một chủ đề trong bài 10–16 (khôi phục ảnh, ảnh màu, wavelet, hình thái học, phân vùng, trích chọn đặc trưng, phân loại mẫu), hoặc một bài báo về giấu tin, thuỷ vân, nén, hợp nhất ảnh như các ứng dụng đã xem. Tham khảo thêm khung “Đề tài đồ án các khoá trước” ở Phụ lục.

Gợi ý chuẩn bị: chọn bài báo ngắn, xác định đầu vào/đầu ra, dựng lại một demo nhỏ bằng Python hoặc MATLAB và so sánh với kết quả trong bài báo (cách đọc báo: trang “Các nguồn tài liệu khác” ở Phụ lục).

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 15 / 29

![page 21](pdfimg_Bai_00/image-016.png)


<!-- Page 22 -->

## Tóm tắt bài Ghi nhớ

■ Xử lý ảnh biến ảnh thành ảnh tốt hơn hoặc kết luận. Ảnh số là ma trận số. ■ Học phần 45 tiết (15 buổi × 3 tiết) dạy bài 0–9: nền tảng → miền không gian → miền tần số → nén ảnh. Bài 10–16 có thể tham khảo thêm. ■ Ứng dụng: y tế, an toàn thông tin (giấu tin, thuỷ vân), viễn thám, nhận dạng, nén. ■ Công cụ: Python/OpenCV, MATLAB.

■ Đánh giá: 10% + 15% + 25% + 50%, giữa kỳ ở buổi 8, nghỉ quá 20% số tiết bị cấm thi. 45 Tiết, 15 buổi 10 Bài học trên lớp (0–9) 7 Bài đọc thêm (10–16)

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 16 / 29

![page 22](pdfimg_Bai_00/image-017.png)


<!-- Page 23 -->

## Chuẩn bị cho bài sau Bài tập

Việc cần làm

1. Cài Matlab hoặc Python. Chạy lệnh đọc một ảnh và in kích thước ảnh. 2. Chụp một ảnh bằng điện thoại, tính dung lượng thô M × N × 3 byte và so với kích thước tệp JPEG, suy ra tỉ số nén. 3. Chọn một bài báo (IEEE Xplore, ScienceDirect hoặc Springer) về ứng dụng xử lý ảnh, tóm tắt 5 dòng: bài toán, đầu vào/ra, phương pháp, kết quả. 4. Nếu chọn thuyết trình giữa kỳ: lập nhóm (tối đa 4 bạn) và dự kiến đề tài (một chủ đề trong bài 10–16 hoặc một bài báo khoa học).

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 17 / 29

![page 23](pdfimg_Bai_00/image-018.png)


<!-- Page 24 -->

# Cảm ơn các bạn đã

# lắng nghe

Câu hỏi và thảo luận TS. Đinh Phú Hùng | Bộ môn Mạng và An toàn thông tin Trường Đại học Thủy lợi | hungdp@tlu.edu.vn


<!-- Page 25 -->

6

# Phụ lục

Tự đọc thêm


<!-- Page 26 -->

# Một ảnh đi qua cả lộ trình Xem trước

Ảnh gốc Bài 2: gamma Bài 4: cân bằng Bài 5: lọc trung vị

Bài 6: biên Sobel Bài 7: phổ Fourier Bài 8: thông thấp Bài 9: nén JPEG

Hình 5. Một ảnh thiếu sáng, nhiễu qua các kỹ thuật của từng bài (kết quả thật). ■ Bài 2: gamma 0,6 làm sáng.

■ Bài 4: cân bằng histogram trải mức xám. ■ Bài 5: lọc trung vị 5 × 5 giảm nhiễu. ■ Bài 6: Sobel tìm biên.

■ Bài 7–8: phổ và lọc thông thấp. ■ Bài 9: Nén ảnh JPEG. Khi lưu ảnh với mức chất lượng Q = 15, dung lượng sau nén còn khoảng 1/26,6 so với trước nén.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 18 / 29

![page 26](pdfimg_Bai_00/image-019.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 27 -->

## Cách học của mỗi bài Cách tổ chức

Khái niệm Định nghĩa, công thức Ví dụ tính Từng bước, có kiểm chứng Mã nguồn Python/OpenCV, MATLAB Bài tập Có đáp số

■ Mỗi bài mở đầu bằng mục tiêu và kết thúc bằng tóm tắt, bài tập.

■ Có phần Hỏi nhanh để kiểm tra hiểu bài ngay trên lớp. Mọi số trong ví dụ tính đều được kiểm chứng bằng code. Sinh viên nên tự chạy lại để chắc kết quả.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 19 / 29

![page 27](pdfimg_Bai_00/image-020.png)


<!-- Page 28 -->

# Y tế: chụp cắt lớp (CT) Tái tạo ảnh

Vật thể (phantom) Hình chiếu (sinogram) Ảnh tái tạo

Hình 6. Phantom Shepp–Logan: hình chiếu (sinogram) từ 180 góc rồi tái tạo bằng lọc ngược chiếu. ■ Máy CT đo hình chiếu tia X từ nhiều góc, không đo trực tiếp ảnh.

■ Ảnh được tái tạo bằng toán học (biến đổi Radon, lọc dốc trong miền tần số). ■ Sai số căn quân phương (RMSE) ≈ 0,03 (thang 0–1).

Radon đã chứng minh khả năng tái tạo từ năm 1917. Hounsfield và Cormack hiện thực hoá CT năm 1972 (Nobel Y học 1979).

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 20 / 29

![page 28](pdfimg_Bai_00/image-021.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 29 -->

## Thuỷ vân số Bản quyền, toàn vẹn

Ảnh gốc Có thuỷ vân (42.2 dB) Hiệu số ×12

Hình 7. Thuỷ vân trải phổ: cộng ±α|v| vào 1500 hệ số DCT trung tần. 0.0 0.2 0.4 0.6 0.8 Độ tương quan sim Dò thuỷ vân sau JPEG Q=50

200 khoá sai khoá đúng

Hình 8. Dò thuỷ vân sau khi nén JPEG chất lượng 50. Kết quả thực nghiệm. Ảnh sau nhúng đạt PSNR 42,2 dB so với ảnh gốc. Sau nén JPEG (Q = 50), độ tương quan là 0,947 với khóa đúng và không quá 0,061 với 200 khóa sai đã thử. Phát hiện thủy vân cần ảnh gốc. Tin giấu bằng LSB dễ mất khi nén JPEG, còn thủy vân nhúng ở trung tần vẫn phát hiện được trong ví dụ này.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 21 / 29

![page 29](pdfimg_Bai_00/image-022.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 30 -->

# Viễn thám và giám sát môi trường Ảnh đa phổ

Màu thật (R,G,B) Giả màu (NIR,R,G) NDVI Phân lớp K-means

Hình 9. Cảnh mô phỏng (4 lớp phủ: nước, rừng, ruộng, đô thị và 4 kênh B, G, R, NIR): màu thật, giả màu, chỉ số thực vật, phân lớp.

NDVI = NIR − R NIR + R : thực vật khoẻ phản xạ mạnh cận hồng ngoại. Trung bình mô phỏng: nước −0,48, đô thị 0,10, ruộng 0,62, rừng 0,84. Mỗi điểm ảnh là một vectơ 4 chiều ⇒ phân lớp bằng K‐means khớp 95% với nhãn mô phỏng. Ảnh thật cần thêm hiệu chỉnh hình học.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 22 / 29

![page 30](pdfimg_Bai_00/image-023.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 31 -->

# Nhận dạng: văn bản và khuôn mặt Phân loại, nhận dạng

Ảnh trang văn bản Nhị phân hoá cục bộ Tách ký tự: 208 vùng

Hình 10. Trang văn bản: nhị phân hoá cục bộ rồi tách các thành phần liên thông (208 vùng ký tự/mảnh ký tự).

Hình 11. 4 ảnh mặt và 4 ảnh không phải mặt (25 × 25). Phân loại mặt/không mặt: PCA (20 thành phần) + SVM trên 140 ảnh huấn luyện, độ chính xác 93,3% trên 60 ảnh kiểm thử. Chuỗi chung: ảnh → đặc trưng → bộ phân loại.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 23 / 29

![page 31](pdfimg_Bai_00/image-024.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 32 -->

## Nén ảnh Lưu trữ và truyền

Gốc 8 bit 262 KB JPEG Q=90 59 KB, 40.3 dB JPEG Q=30 16 KB, 31.3 dB JPEG Q=8 7 KB, 27.8 dB

Hình 12. Ảnh 512 × 512, 8 bit (262 KB thô) nén JPEG ở ba mức chất lượng.

Định dạng PNG (không mất) JPEG Q=90 JPEG Q=30 JPEG Q=8

Kích thước 148 KB 59 KB 16 KB 7 KB Tỉ số nén 1,8 4,4 16,7 40,3 PSNR (dB) ∞ 40,3 31,3 27,8

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 24 / 29

![page 32](pdfimg_Bai_00/image-025.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 33 -->

## Tổng hợp ảnh Image fusion

Màu thấp (25.2 dB) Xám cao Hợp nhất (29.3 dB)

Hình 13. Tổng hợp ảnh màu phân giải thấp với ảnh xám phân giải cao (công thức Brovey). ■ Mục đích. Hợp nhất ảnh để tận dụng thông tin bổ sung từ nhiều nguồn. Ví dụ, trong viễn thám, pan‐sharpening kết hợp ảnh màu với ảnh toàn sắc có độ phân giải cao hơn. ■ Ví dụ trong hình. Ảnh màu bên trái được giảm độ phân giải 4× nên còn màu sắc nhưng thiếu chi tiết. Phương pháp Brovey kết hợp màu sắc của ảnh này với thông tin sáng tối từ ảnh xám sắc nét ở giữa. Ảnh hợp nhất bên phải có chi tiết rõ hơn, với PSNR tăng từ 25,2 lên 29,3 dB.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 25 / 29

![page 33](pdfimg_Bai_00/image-026.png)

<!-- Image omitted -->

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 34 -->

## Các bài toán của môn học Tổng hợp

Bài toán Kỹ thuật cốt lõi Bài liên quan

Giấu tin trong ảnh Lượng tử hoá, mặt phẳng bit, histogram 1, 3, 4

Thuỷ vân số Biến đổi (DCT/Fourier), độ bền với nén 7, 9 Tăng cường chất lượng ảnh Biến đổi điểm, histogram, lọc 2, 3, 4, 5 Hợp nhất ảnh y học, viễn thám Lọc, biến đổi, phép toán số học 5, 7, 8 Phân vùng, tách đối tượng Biên, ngưỡng, thành phần liên thông 1, 4, 6 Nén ảnh Entropy, mã hoá, DCT 9 Phân loại, nhận dạng Đặc trưng + bộ phân loại Giới thiệu

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 26 / 29

![page 34](pdfimg_Bai_00/image-027.png)


<!-- Page 35 -->

## Tài liệu tham khảo Sách

■ Đinh Phú Hùng, Nguyễn Huy Đức, Giáo trình Xử lý ảnh số, NXB Bách khoa Hà nội, 2022. ■ Lương Mạnh Bá, Nguyễn Thanh Thủy, Nhập môn xử lý ảnh số, NXB Khoa học và Kỹ thuật, 2007. ■ R. C. Gonzalez, R. E. Woods, S. L. Eddins, Digital Image Processing, Prentice Hall, 3rd ed. ■ R. C. Gonzalez, R. E. Woods, S. L. Eddins, Digital Image Processing Using MATLAB, Prentice Hall, 3rd ed. ■ R. C. Gonzalez, R. E. Woods, Digital Image Processing, 4th ed., Pearson, 2018 (bản mới nhất).

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 27 / 29

![page 35](pdfimg_Bai_00/image-028.png)


<!-- Page 36 -->

## Các nguồn tài liệu khác Bài báo, tài liệu trực tuyến

■ IEEE Xplore: ieeexplore.ieee.org

■ ScienceDirect: sciencedirect.com

■ Springer: link.springer.com Đọc một bài báo trong 5 bước

Bước 1. Đọc tóm tắt, kết luận. Bước 2. Xác định bài toán, đầu vào/đầu ra. Bước 3. Tìm sơ đồ khối phương pháp. Bước 4. Xem kết quả, độ đo. Bước 5. Dựng lại demo nhỏ bằng code.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 28 / 29

![page 36](pdfimg_Bai_00/image-029.png)


<!-- Page 37 -->

## Một số hướng đề tài môn học Tham khảo

■ Nâng cao chất lượng ảnh. ■ Tổng hợp hình ảnh. ■ Giấu tin trong ảnh. ■ Thuỷ vân số.

■ Phân loại ảnh. ■ Phân đoạn ảnh.

■ Nhận dạng ảnh.

■ Phát hiện biên.

Nhiều đề tài thuộc mảng này đều đã được sinh viên làm đồ án và NCKH.

Xử lý ảnh số | Giới thiệu môn học | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 29 / 29

![page 37](pdfimg_Bai_00/image-030.png)

