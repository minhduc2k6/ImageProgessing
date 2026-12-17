<!-- Page 1 -->

XỬ LÝ ẢNH SỐ | Bài 2

# Biến đổi điểm cơ bản

### Nâng cao chất lượng ảnh trong miền không

### gian: âm bản, logarit, luỹ thừa

TS. Đinh Phú Hùng Bộ môn Mạng và An toàn thông tin | Trường Đại học Thủy lợi hungdp@tlu.edu.vn | Năm học 2026–2027

![page 1](pdfimg_Bai_02/image-001.png)


<!-- Page 2 -->

## Mục tiêu học tập Bài 2

Sau bài này sinh viên có thể: 1. Phân biệt tăng cường ảnh với khôi phục ảnh, miền không gian với miền tần số. 2. Tính độ sáng, độ tương phản, entropy, độ sắc nét và MSE, PSNR, SSIM: nêu đúng đầu vào, đầu ra, các bước và tính được trên ma trận 5 × 5, 3 bit.

3. Viết và cài đặt phép biến đổi điểm s = T(r) bằng bảng tra (LUT). Lập bảng tra 8 mức rồi áp lên ảnh. 4. Biết cách tính và chọn đúng phép âm bản, logarit, luỹ thừa cho ảnh tối, ảnh sáng, ảnh có dải động lớn. 5. Giải thích hiệu chỉnh gamma của màn hình, cách mã hoá gamma và bẫy gamma khi xử lý ảnh. 7 Chỉ số đánh giá chất lượng 4 Phép biến đổi điểm (kể cả logarit ngược) 5×5 Ảnh F 3 bit xuyên suốt bài

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 1 / 71

![page 2](pdfimg_Bai_02/image-002.png)


<!-- Page 3 -->

### Nội dung bài giảng

1 Tổng quan

2 Chỉ số đánh giá

3 Biến đổi điểm

4 Hiệu chỉnh gamma

5 Tổng kết

6 Phụ lục

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 2 / 71

![page 3](pdfimg_Bai_02/image-003.png)


<!-- Page 4 -->

### Kế hoạch bài giảng 4 tiết: tiết 6–9 của học phần

Tiết trong bài Tiết học phần Nội dung Mục

1/4 Tiết 6 Bài toán nâng cao chất lượng ảnh, độ sáng, độ tương phản, entropy Tổng quan, Chỉ số đánh giá

2/4 Tiết 7 Độ sắc nét, MSE, PSNR, SSIM, hạn chế của PSNR Chỉ số đánh giá

3/4 Tiết 8 Toán tử điểm, bảng tra LUT, biến đổi âm bản, logarit và logarit ngược Biến đổi điểm

4/4 Tiết 9 Luỹ thừa (gamma), gamma của màn hình, mã hoá gamma, bẫy gamma, tổng kết và bài tập Biến đổi điểm, Hiệu chỉnh gamma, Tổng kết

Phần Phụ lục: đọc thêm / tự học ở cuối bài.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 3 / 71

![page 4](pdfimg_Bai_02/image-004.png)


<!-- Page 5 -->

1

# Tổng quan

Nâng cao chất lượng ảnh: bài toán, hai nhóm kỹ thuật, miền không gian và miền tần số


<!-- Page 6 -->

# Vì sao cần nâng cao chất lượng ảnh? Động lực

Hình 1. Bốn lỗi thường gặp của ảnh thu nhận: thiếu sáng, thừa sáng, thiếu tương phản, nhiễu. Mỗi lỗi có biểu đồ mức xám (histogram) đặc trưng và có một nhóm kỹ thuật xử lý tương ứng.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 4 / 71

![page 6](pdfimg_Bai_02/image-005.png)

![page 6](pdfimg_Bai_02/image-006.png)


<!-- Page 7 -->

### Tăng cường ảnh và khôi phục ảnh Hai giai đoạn

Tiêu chí Tăng cường ảnh (enhancement) Khôi phục ảnh (restoration)

Mục tiêu Làm ảnh phù hợp hơn cho người xem hoặc cho bước xử lý sau. Ước lượng lại ảnh gốc trước khi bị suy giảm. Mô hình Không cần mô hình suy giảm. Cần mô hình g = h ∗ f + n. Tiêu chí Chủ quan, phụ thuộc mục đích. Khách quan, đo bằng MSE, PSNR. Ví dụ Kéo giãn tương phản, gamma, cân bằng histogram, làm sắc nét. Khử mờ do chuyển động, khử nhiễu, khử méo ống kính.

Bài này và bốn bài kế tiếp thuộc nhóm tăng cường ảnh: điều chỉnh mức xám, lọc nhiễu, làm nổi biên.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 5 / 71

![page 7](pdfimg_Bai_02/image-007.png)


<!-- Page 8 -->

## Miền không gian và miền tần số Hai cách làm việc

Miền không gian

Thao tác trực tiếp trên các điểm ảnh:

g(x, y) = T \[ f(x, y) \]

f T g Miền tần số

Biến đổi sang phổ, nhân với bộ lọc, biến đổi ngược:

G(u, v) = H(u, v) F(u, v)

f F HF g

Hai cách liên hệ chặt chẽ qua định lý tích chập. Bài 2 đến bài 6 làm việc trong miền không gian. Bài 7 và 8 chuyển sang miền tần số.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 6 / 71

![page 8](pdfimg_Bai_02/image-008.png)


<!-- Page 9 -->

### Hai nhóm kỹ thuật Theo kích thước lân cận

r

Lân cận 1 × 1: biến đổi điểm

Đầu ra chỉ phụ thuộc một điểm ảnh: s = T(r). Gồm âm bản, logarit, luỹ thừa (bài 2), tuyến tính từng phần (bài 3), histogram (bài 4). Lân cận m × n: lọc không gian

Đầu ra phụ thuộc cả vùng quanh điểm ảnh. Gồm lọc làm mượt, lọc trung vị, làm sắc nét, dò biên (bài 5, 6).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 7 / 71

![page 9](pdfimg_Bai_02/image-009.png)


<!-- Page 10 -->

2

# Chỉ số đánh giá

Độ sáng, độ tương phản, entropy, độ sắc nét, MSE, PSNR, SSIM


<!-- Page 11 -->

## Hệ thống các chỉ số đánh giá Hai nhóm

Không cần ảnh tham chiếu

Chỉ cần một ảnh f cỡ M × N, mô tả đặc tính của chính ảnh đó: ■ Độ sáng trung bình µ.

■ Độ tương phản σ 2 (hoặc σ).

■ Lượng thông tin (entropy) H.

■ Độ sắc nét G. Cần ảnh tham chiếu

So sánh ảnh xử lý ˆf với ảnh chuẩn f, đo mức sai khác: ■ Sai số bình phương trung bình MSE. ■ Tỉ số tín hiệu trên nhiễu đỉnh PSNR. ■ Độ tương đồng cấu trúc SSIM.

Quy ước: f(x, y) ∈ \[0, L − 1\], x là hàng, y là cột. Mọi ví dụ 5 × 5 dùng ảnh 3 bit (L = 8, mức 0–7), giữ nguyên thang 0–7. Toạ độ (x, y) đếm từ 0, gốc (0, 0) ở góc trên trái. Khi nói bằng lời “hàng 3, cột 3” là đếm từ 1, tức f(2, 2).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 8 / 71

![page 11](pdfimg_Bai_02/image-010.png)


<!-- Page 12 -->

## Ảnh ví dụ chung F: 5 × 5, 3 bit Dùng xuyên suốt bài

Ảnh F (L = 8)

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6

∑ f = 86, MN = 25 rk 0 1 2 3 4 5 6 7

nk 0 6 7 1 0 4 6 1 p(rk) 0 0,24 0,28 0,04 0 0,16 0,24 0,04

0 0 6

1 7

2 1 3 0 4 4

5 6

6 1 7 h(rk) = nk

■ Vùng tối bên trái (mức 1–3), vùng sáng bên phải (mức 5–6), biên dọc giữa y = 2 và y = 3.

■ Một điểm nhiễu xung “muối” f(2, 2) = 7 (hàng 3, cột 3 nếu đếm từ 1). Không có mức 0 và 4.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 9 / 71

![page 12](pdfimg_Bai_02/image-011.png)


<!-- Page 13 -->

## Độ sáng trung bình Chỉ số 1: µ

µ = 1

### MN

M ∑−1

x=0 N ∑−1

y=0

### f(x, y)

### Tính độ sáng trung bình

Vào: ảnh f cỡ M × N, mức xám 0, . . . , L − 1. Ra: một số µ ∈ \[0, L − 1\]. Các bước: Bước 1. Cộng mọi điểm ảnh: S = ∑ x,y f(x, y). Bước 2. Chia cho số điểm ảnh: µ = S/(MN). (Tương đương theo histogram: µ = ∑ k rk p(rk).) Hình 2. Cùng một cảnh với ba độ sáng: µ nhỏ là ảnh tối, µ lớn là ảnh sáng.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 10 / 71

![page 13](pdfimg_Bai_02/image-012.png)

![page 13](pdfimg_Bai_02/image-013.png)


<!-- Page 14 -->

## Ví dụ 5 × 5, 3 bit: độ sáng µ Hai cách tính trên F

Ảnh F Tổng hàng

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 14

16

20

18

18

Hàng x = 0: 1 + 1 + 2 + 5 + 5 = 14. Cách 1: cộng trực tiếp

S = 14 + 16 + 20 + 18 + 18 = 86

µ = 86 25 = 3,44

Cách 2: theo histogram µ = ∑ k rkp(rk)

rk 1 2 3 5 6 7 ∑

p(rk) 0,24 0,28 0,04 0,16 0,24 0,04 1 rkp(rk) 0,24 0,56 0,12 0,80 1,44 0,28 3,44

µ = 3,44 ≈ L/2: ảnh trung bình. Nhưng vùng trái (y ≤ 2) có µ = 2,0, vùng phải (y ≥ 3) có µ = 5,6: cần thêm σ.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 11 / 71

![page 14](pdfimg_Bai_02/image-014.png)


<!-- Page 15 -->

## Độ tương phản Chỉ số 2: σ

2

σ 2 = 1

### MN

∑

x,y f 2 (x, y) − µ 2 , σ = √ σ 2

### Tính độ tương phản

Vào: ảnh f cỡ M × N. Ra: phương sai σ 2 ≥ 0 và độ lệch chuẩn

σ ∈ \[0,(L − 1)/2\]. Các bước: Bước 1. Tính µ (khung trước). Bước 2. Tính S2 = ∑ x,y f 2 (x, y). Bước 3. σ 2 = S2/(MN) − µ 2 (chia cho MN: độ lệch chuẩn tổng thể). Bước 4. σ = √ σ2. Hình 3. Cùng độ sáng nhưng σ khác nhau: σ nhỏ cho ảnh nhợt, σ lớn cho ảnh gắt.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 12 / 71

![page 15](pdfimg_Bai_02/image-015.png)

![page 15](pdfimg_Bai_02/image-016.png)


<!-- Page 16 -->

## Ví dụ 5 × 5, 3 bit: độ tương phản σ Tính S2 qua histogram

Mức rk nk r 2 k nkr 2 k

1 6 1 6 2 7 4 28 3 1 9 9 5 4 25 100 6 6 36 216 7 1 49 49

S2 = ∑ nkr 2 k 408

Kiểm tra: 6 + 7 + 1 + 4 + 6 + 1 = 25 = MN ✓ Thay số, µ = 3,44

σ 2 = 408 25 − 3,442 = 16,32 − 11,8336 = 4,4864 σ = √ 4,4864 ≈ 2,12

Cách kiểm: 1 25 ∑ (f − µ) 2 , điểm nhiễu góp (7 − 3,44)2 /25 = 0,51, tức 11% phương sai.

σ ≈ 2,12 so với mức tối đa (L−1)/2 = 3,5: tương phản khá cao, do hai vùng tối–sáng.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 13 / 71

![page 16](pdfimg_Bai_02/image-017.png)


<!-- Page 17 -->

# Lượng thông tin (entropy) Chỉ số 3: H

H = − L ∑−1

k=0 pk log2 pk, pk = nk

### MN

### Tính entropy

Vào: ảnh f cỡ M × N, L mức xám. Ra: H ∈ \[0, log2 L\] (bit/điểm ảnh). Các bước: Bước 1. Lập histogram nk, k = 0, . . . , L − 1. Bước 2. Xác suất pk = nk/(MN). Bước 3. Với mỗi pk > 0 tính −pk log2 pk (quy ước 0 log 0 = 0). Bước 4. Cộng các số hạng: H. Hình 4. Giảm số mức xám làm giảm entropy. Ảnh hằng: H = 0, 256 mức phân bố đều: H = 8 bit.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 14 / 71

![page 17](pdfimg_Bai_02/image-018.png)

![page 17](pdfimg_Bai_02/image-019.png)


<!-- Page 18 -->

## Ví dụ 5 × 5, 3 bit: entropy H Bảng từng mức xám của F

rk nk pk log2 pk −pk log2 pk

0 0 0 – 0 1 6 0,24 −2,059 0,494 2 7 0,28 −1,837 0,514 3 1 0,04 −4,644 0,186 4 0 0 – 0 5 4 0,16 −2,644 0,423 6 6 0,24 −2,059 0,494 7 1 0,04 −4,644 0,186

H = ∑ 2,297 bit Một dòng: r = 1: p = 6/25 = 0,24,

−0,24 · (−2,059) = 0,494. Các mức vắng (0 và 4) có p = 0 nên không đóng góp.

H = 2,30 bit so với tối đa log2 8 = 3 bit: không cần 3 bit/điểm, ảnh 25 điểm cần tối thiểu ≈ 57,4 bit (so với 75 bit thô).

### Xem bài 9.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 15 / 71

![page 18](pdfimg_Bai_02/image-020.png)


<!-- Page 19 -->

## Kết thúc tiết 1 / 4 Tóm tắt và hỏi nhanh

Ta vừa học

- Tăng cường ảnh khác khôi phục ảnh, biến đổi điểm (lân cận 1 × 1) khác lọc không gian (lân cận

m × n).

- Trên ảnh F (5 × 5, 3 bit): µ = 3,44, σ

2 = 4,4864 nên σ ≈ 2,12, H ≈ 2,30 bit.

Hỏi nhanh (1–2 phút) 1) Ảnh nhị phân gồm 50% điểm đen, 50% điểm trắng có entropy bao nhiêu bit? 2) Nhân mọi điểm ảnh với 0,5 (không bị cắt xén): µ và σ đổi thế nào?

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 16 / 71

![page 19](pdfimg_Bai_02/image-021.png)


<!-- Page 20 -->

## Độ sắc nét Chỉ số 4: G

G = 1

### MN

∑

x,y √ G2 x (x, y) + G2 y

### (x, y)

### Tính độ sắc nét

Vào: ảnh f cỡ M × N. Ra: G ≥ 0 (độ lớn gradient trung bình). Các bước: Bước 1. Gx = f(x, y+1) − f(x, y), Gy = f(x+1, y) − f(x, y) (cột, hàng cuối = 0). Bước 2. m = √ G2 x + G2 y tại mỗi điểm. Bước 3. G là trung bình của m. Hình 5. Làm mờ giảm G, làm sắc nét tăng G (thang \[0, 255\]).

Ảnh mờ: G nhỏ, nhiều chi tiết: G lớn.

### Nhạy với nhiễu: nhiễu cũng làm G tăng.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 17 / 71

![page 20](pdfimg_Bai_02/image-022.png)

![page 20](pdfimg_Bai_02/image-023.png)


<!-- Page 21 -->

## Ví dụ 5 × 5: độ sắc nét (1/2) Sai phân Gx và Gy

Ảnh F Gx = f(x, y+1) − f(x, y) Gy = f(x+1, y) − f(x, y)

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 0 1 3 0 0

1 0 3 1 0

0 6 −2 1 0

0 0 4 0 0

1 1 3 0 0 0 1 0 0 1

0 −1 5 0 0

1 1 −5 1 0

−1 0 1 0 0

0 0 0 0 0

Thay số (toạ độ đếm từ 0). Hàng x = 2: Gx(2, 1) = f(2, 2) − f(2, 1) = 7 − 1 = 6 và Gx(2, 2) = f(2, 3) − f(2, 2) = 5−7 = −2 (nhảy lên rồi xuống do điểm nhiễu). Cột y = 2: Gy(1, 2) = f(2, 2)−f(1, 2) = 7−2 = 5, Gy(2, 2) = f(3, 2) − f(2, 2) = 2 − 7 = −5. Biên thật giữa y = 2 và y = 3 cho Gx(x, 2) = 3 hoặc 4 (trừ hàng x = 2 bị nhiễu). Cột cuối y = 4 và hàng cuối x = 4 bằng 0 (không có điểm kế tiếp).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 18 / 71

![page 21](pdfimg_Bai_02/image-024.png)


<!-- Page 22 -->

## Ví dụ 5 × 5: độ sắc nét (2/2) Độ lớn và trung bình G

Độ lớn m = √ G2 x + G2 y

0 1,41 3 0 1

1 1 5,83 1 0

1 6,08 5,39 1,41 0

1 0 4,12 0 0

1 1 3 0 0 Hàng x 0 1 2 3 4

∑ m 5,41 8,83 13,88 5,12 5,00

Kết quả

Ví dụ ô (2, 1): √ 6 2 + 12 = 6,08.

G = 38,25 25 = 1,53 (mức xám/điểm ảnh).

Thay điểm nhiễu 7 bằng 2 thì G giảm còn 1,13: nhiễu muối làm G tăng khoảng 35% dù ảnh không sắc nét hơn.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 19 / 71

![page 22](pdfimg_Bai_02/image-025.png)


<!-- Page 23 -->

## MSE và PSNR Chỉ số có tham chiếu

### Sai số bình phương trung bình

MSE = 1

### MN

∑

x,y \[ f(x, y) − ˆf(x, y) \]2

### Tỉ số tín hiệu trên nhiễu đỉnh

PSNR = 10 log10 (L − 1)2

### MSE

### \[dB\]

(L − 1) là giá trị lớn nhất có thể (MAX): 255 cho ảnh 8 bit, 7 cho ảnh 3 bit (MAX2 = 49). MSE = 0 thì PSNR

= ∞.

### Tính MSE và PSNR

Vào: ảnh gốc f và ảnh xử lý ˆf cùng cỡ M × N, L. Ra: MSE ≥ 0, PSNR (dB). Các bước: Bước 1. Sai khác d = ˆf − f tại mọi điểm. Bước 2. Bình phương: d 2 . Bước 3. MSE = 1 MN ∑ d 2 . Bước 4. PSNR = 10 log10 \[ (L − 1)2 /MSE \] .

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 20 / 71

![page 23](pdfimg_Bai_02/image-026.png)


<!-- Page 24 -->

## Ví dụ 5 × 5: MSE và PSNR (1/2) Tạo ảnh suy giảm Fˆ từ F

Ảnh F Nhiễu D Fˆ = F + D

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 0 +1 0 0 0

0 0 0 −1 0

0 0 −2 0 0

0 +1 0 0 +1

−1 0 0 0 0 1 2 2 5 5

1 2 2 4 6

1 1 5 5 6

2 3 2 6 7

0 2 3 6 6 Cách dẫn xuất. Cộng nhiễu ±1 ở 5 điểm và −2 ở điểm nhiễu muối: (0, 1)+1, (1, 3)−1, (2, 2)−2 (7 → 5), (3, 1)+1, (3, 4)+1,(4, 0)−1 (toạ độ (x, y) đếm từ 0). Mọi giá trị vẫn nằm trong \[0, 7\] nên không cần chặn (clip).

### Fˆ mô phỏng ảnh sau xử lý lỗi

nhẹ. F là chuẩn.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 21 / 71

![page 24](pdfimg_Bai_02/image-027.png)


<!-- Page 25 -->

## Ví dụ 5 × 5: MSE và PSNR (2/2) Bình phương, trung bình, loga

Bình phương d 2

0 1 0 0 0

0 0 0 1 0

0 0 4 0 0

0 1 0 0 1

1 0 0 0 0

### Tính từng bước

1. ∑ d 2 = 5 · 1 + 1 · 4 = 9 (năm điểm sai ±1, một điểm sai 2).

2. MSE = 9 25 = 0,36.

3. PSNR = 10 log10 7 2 0,36 = 10 log10 136,11 ≈ 21,34 dB.

### Chỉ sai 6/25 điểm và nhẹ, nhưng thang 3 bit hẹp nên PSNR

chỉ ≈ 21 dB. Nếu nhầm MAX= 255: 52,6 dB, sai hơn 30

### dB.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 22 / 71

![page 25](pdfimg_Bai_02/image-028.png)


<!-- Page 26 -->

# Hạn chế của MSE và PSNR Cần cảnh giác

Hình 6. Cùng MSE ≈ 100 (PSNR ≈ 28,1 dB) nhưng cảm nhận khác hẳn: nhiễu rất khó chịu (SSIM 0,61), tăng sáng gần như không thấy (SSIM 0,97).

### MSE và PSNR xử lý mọi điểm ảnh độc lập, như nhau, không phản ánh cấu trúc không gian. Ảnh

### dịch đi một điểm ảnh có PSNR thấp mà mắt người khó phân biệt.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 23 / 71

![page 26](pdfimg_Bai_02/image-029.png)

![page 26](pdfimg_Bai_02/image-030.png)


<!-- Page 27 -->

## SSIM: độ tương đồng cấu trúc Chỉ số có tham chiếu

### Tính SSIM (toàn cục)

Vào: ảnh gốc f, ảnh so sánh ˆf cùng cỡ, L. Ra: SSIM ∈ \[−1, 1\] (bằng 1 khi trùng nhau). Các bước: Bước 1. µf , µfˆ (độ sáng trung bình). Bước 2. σ 2 f , σ2 fˆ và hiệp phương sai σffˆ = f ˆf − µfµfˆ.

Bước 3. C1 = (0,01(L−1))2 , C2 = (0,03(L−1))2 . Bước 4. Thay vào công thức SSIM. (Cục bộ: làm bước 1–4 cho từng cửa sổ trượt rồi lấy trung bình.) Ba thành phần so sánh: ■ Độ sáng: µf so với µfˆ

■ Độ tương phản: σf so với σfˆ

■ Cấu trúc: qua hiệp phương sai σffˆ

C1, C2 tránh chia cho 0. Python (cửa sổ trượt): hàm structural\_similarity của skimage.metrics, tham số data\_range=255.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 24 / 71

![page 27](pdfimg_Bai_02/image-031.png)


<!-- Page 28 -->

## Ví dụ 5 × 5: SSIM toàn cục (1/2) So F với Fˆ, L − 1 = 7

C1 = (0,01 · 7)2 = 0,0049, C2 = (0,03 · 7)2 = 0,0441.

F Fˆ

∑ 86 85

µ 3,44 3,40 ∑ f 2 408 395

σ 2 4,4864 4,24

∑ f ˆf 397

σffˆ 4,184

### Thay số

σffˆ = 397 25 − 3,44 · 3,40 = 15,88 − 11,696 = 4,184

l = 2 · 3,44 · 3,40 + 0,0049 3,442 + 3,402 + 0,0049 = 23,3969 23,3985 = 0,9999

cs = 2 · 4,184 + 0,0441 4,4864 + 4,24 + 0,0441 = 8,4121 8,7705 = 0,9591

SSIM = l · cs ≈ 0,959

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 25 / 71

![page 28](pdfimg_Bai_02/image-032.png)


<!-- Page 29 -->

## Ví dụ 5 × 5: SSIM toàn cục (2/2) PSNR và SSIM nhìn khác nhau

Ảnh F + = min(F + 1, 7) (tăng sáng)

2 2 3 6 6

2 3 3 6 7

2 2 7 6 7

3 3 3 7 7

2 3 4 7 7

Mọi điểm tăng 1 trừ các điểm 7 (bị chặn): ∑ d 2 = 24. MSE = 24/25 = 0,96, PSNR = 10 log10(49/0,96) = 17,08 dB. Bảng 1. So sánh hai ảnh suy giảm của F. Ảnh MSE PSNR SSIM

### Fˆ (nhiễu) 0,36 21,34 0,959

F

### + (tăng sáng) 0,96 17,08 0,966

Theo PSNR thì F + xấu hơn, theo SSIM thì

### tốt hơn: nó giữ nguyên cấu trúc (chỉ tăng

sáng), còn Fˆ làm xáo trộn cấu trúc cục bộ.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 26 / 71

![page 29](pdfimg_Bai_02/image-033.png)


<!-- Page 30 -->

## Tổng hợp các chỉ số Dùng khi nào

Chỉ số Tham chiếu Thang Ý nghĩa và hạn chế Trên F (3 bit)

Độ sáng µ Không \[0, L − 1\] Tối hay sáng, không nói gì về chi tiết 3,44

Tương phản σ Không \[0,(L − 1)/2\] Độ trải mức xám, bị đánh lừa khi cắt xén 2,12

Entropy H Không \[0, log2 L\] bit Lượng thông tin, bỏ qua vị trí điểm ảnh 2,30 bit

Sắc nét G Không ≥ 0 Lượng biên, nhạy với nhiễu 1,53 MSE, PSNR Có MSE ≥ 0, dB Sai số điểm–điểm, không theo cảm nhận 0,36, 21,3 dB

SSIM Có \[−1, 1\] Gần cảm nhận hơn, tính cục bộ nên tốn hơn 0,959

Hai dòng cuối so F với Fˆ (khung ví dụ MSE).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 27 / 71

![page 30](pdfimg_Bai_02/image-034.png)


<!-- Page 31 -->

### Hỏi nhanh Chỉ số

1. Ảnh nhị phân 50% điểm đen, 50% điểm trắng có entropy bằng bao nhiêu? Ảnh hằng thì sao? 2. Nhân mọi điểm ảnh với 0,5 (không bị cắt xén): µ và σ đổi như thế nào? 3. Hai ảnh có cùng µ và cùng σ, liệu có chắc giống nhau không? Chỉ số nào phát hiện được sự khác biệt? 4. Vì sao khi so sánh hai phương pháp khử nhiễu ta nên báo cáo cả PSNR lẫn SSIM? 5. Với ảnh F, thay điểm nhiễu muối 7 bằng 2: µ, σ 2 , G đổi ra sao? H đổi theo chiều nào?

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 28 / 71

![page 31](pdfimg_Bai_02/image-035.png)


<!-- Page 32 -->

## Kết thúc tiết 2 / 4 Tóm tắt và hỏi nhanh

Ta vừa học

- Độ sắc nét G = 1,53 trên F, thay điểm nhiễu muối 7 bằng 2 thì G giảm còn 1,13: G nhạy với

nhiễu.

- MSE = 0,36, PSNR ≈ 21,34 dB với MAX = 7, nhầm MAX = 255 thì ra 52,6 dB.

- SSIM = 0,959 cho Fˆ (nhiễu) và 0,966 cho F

+ (tăng sáng), dù PSNR của F + chỉ 17,08 dB.

Hỏi nhanh (1–2 phút) 1) Vì sao F + có PSNR thấp hơn Fˆ nhưng SSIM lại cao hơn? 2) Vì sao với ảnh 3 bit phải lấy MAX = 7 chứ không phải 255?

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 29 / 71

![page 32](pdfimg_Bai_02/image-036.png)


<!-- Page 33 -->

3

# Biến đổi điểm

Khung s = T(r), bảng tra LUT, âm bản, logarit, luỹ thừa


<!-- Page 34 -->

## Toán tử điểm: khung s = T(r) Biến đổi mức xám

Biến đổi điểm

Mỗi điểm ảnh được biến đổi độc lập bởi cùng một hàm T một biến:

g(x, y) = T \[ f(x, y) \] ⇐⇒ s = T(r)

Biến đổi điểm tổng quát

Vào: ảnh f (L mức), hàm T. Ra: ảnh g cùng cỡ, mức xám trong \[0, L − 1\]. Các bước: với mỗi điểm (x, y): Bước 1. r = f(x, y). Bước 2. s = T(r), làm tròn, chặn vào \[0, L − 1\]. Bước 3. g(x, y) = s. Ảnh vào f(x, y) s = T(r) Ảnh ra

g(x, y)

### Hai cách xác định T:

■ Chọn hàm theo mục đích (bài 2, 3).

■ Suy ra từ histogram của ảnh (bài 4). T thường đơn điệu tăng (giữ thứ tự sáng–tối) và ánh xạ \[0, L − 1\] vào chính nó (không tràn dải).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 30 / 71

![page 34](pdfimg_Bai_02/image-037.png)


<!-- Page 35 -->

# Cài đặt bằng bảng tra (LUT) Hiệu quả

### Biến đổi bằng bảng tra

Vào: ảnh f (L mức), hàm T. Ra: ảnh g. Các bước: Bước 1. Với k = 0, . . . , L − 1: LUT\[k\] = round ( T(k) ) , chặn vào \[0, L − 1\]. Bước 2. Với mỗi điểm: g(x, y) = LUT \[ f(x, y) \] .

Ảnh 8 bit chỉ có 256 giá trị vào khác nhau: tính T một lần cho mỗi giá trị rồi tra bảng.

Ảnh 1000 × 1000: 256 lần tính hàm thay vì 106

### lần.

Bảng 2. Ví dụ LUT âm bản cho ảnh 3 bit (L = 8): s = 7 − r.

r 0 1 2 3 4 5 6 7 s 7 6 5 4 3 2 1 0

Điểm có r = 5 thay bằng LUT\[5\] = 2.

r = np.arange(256) lut = 255 ‐ r # LUT am ban, s = 255 ‐ r out = lut.astype(np.uint8)\[img\] # tra bang

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 31 / 71

![page 35](pdfimg_Bai_02/image-038.png)


<!-- Page 36 -->

## Họ các hàm biến đổi cơ bản Tổng quan

■ Âm bản: đảo thang xám. ■ Logarit: giãn vùng tối, nén vùng sáng. ■ Logarit ngược: ngược lại. ■ Luỹ thừa: γ < 1 giống logarit, γ > 1 giống logarit ngược, có tham số điều khiển.

Đường cong dốc hơn 45◦ thì các mức xám được giãn, thoải hơn thì bị nén. Hình 7. Các hàm biến đổi cơ bản trên thang \[0, 255\].

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 32 / 71

![page 36](pdfimg_Bai_02/image-039.png)

![page 36](pdfimg_Bai_02/image-040.png)


<!-- Page 37 -->

# Phép biến đổi âm bản Định nghĩa

s = (L − 1) − r

### Âm bản

Vào: ảnh f (L mức). Ra: ảnh g cùng cỡ. Các bước: Bước 1. Lập LUT\[k\] = L − 1 − k. Bước 2. Với mỗi điểm: g(x, y) = L − 1 − f(x, y).

Hình 8. Đồ thị phép âm bản: đường chéo ngược. ■ Tính chất: T(T(r)) = r, histogram lật ngược, µ ′ = L − 1 − µ, σ ′ = σ, H′ = H.

■ Ứng dụng: ảnh y khoa (nhũ ảnh, X‐quang) khi chi tiết sáng nằm trong vùng tối lớn.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 33 / 71

![page 37](pdfimg_Bai_02/image-041.png)

![page 37](pdfimg_Bai_02/image-042.png)


<!-- Page 38 -->

## Ví dụ 5 × 5, 3 bit: âm bản s = 7 − r áp lên F

Ảnh F Âm bản s = 7 − r

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 6 6 5 2 2

6 5 5 2 1

6 6 0 2 1

5 5 5 1 1

6 5 4 1 1

### Thay số

r = 1 7→ 6, r = 5 7→ 2, r = 7 7→ 0 (nhiễu muối thành nhiễu tiêu). µ ′ = 89 25 = 3,56 = 7 − 3,44 ✓

Mức 0 1 2 3 4 5 6 7

n(r) 0 6 7 1 0 4 6 1 n(s) 1 6 4 0 1 7 6 0

n(s) = n(7 − s): histogram lật, σ, H không đổi.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 34 / 71

![page 38](pdfimg_Bai_02/image-043.png)


<!-- Page 39 -->

## Âm bản: ảnh thật Histogram lật qua điểm giữa

Hình 9. Âm bản của ảnh quen thuộc và của ảnh có chi tiết sáng trên nền tối: vùng sáng nhỏ trở thành vùng tối nhỏ trên nền sáng.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 35 / 71

![page 39](pdfimg_Bai_02/image-044.png)

![page 39](pdfimg_Bai_02/image-045.png)


<!-- Page 40 -->

# Phép biến đổi logarit Định nghĩa

s = c ln(1 + r), c = L − 1

### lnL

### Biến đổi logarit

Vào: ảnh f (L mức). Ra: ảnh g cùng cỡ. Các bước: Bước 1. c = (L − 1)/ lnL (45,99 khi L = 256, 3,366 khi L = 8). Bước 2. LUT\[k\] = round ( c ln(1+k) ) , k = 0, . . . , L−1. Bước 3. g(x, y) = LUT \[ f(x, y) \] . Hình 10. Họ đường cong logarit theo c, c > c0 gây bão hoà. Cộng 1 để xác định tại r = 0. Độ giãn ds dr = c 1+r : ≈ 46 ở r = 0, ≈ 0,18 ở r = 255 (chênh 256 lần).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 36 / 71

![page 40](pdfimg_Bai_02/image-046.png)

![page 40](pdfimg_Bai_02/image-047.png)


<!-- Page 41 -->

## Ví dụ 5 × 5, 3 bit: logarit (1/2) Lập bảng tra, c = 7/ ln 8

c = L − 1 lnL = 7 ln 8 = 7 2,0794 = 3,3663

r 0 1 2 3 4 5 6 7

1 + r 1 2 3 4 5 6 7 8 ln(1 + r) 0 0,6931 1,0986 1,3863 1,6094 1,7918 1,9459 2,0794

c ln(1 + r) 0 2,333 3,698 4,667 5,418 6,032 6,550 7,000

s = round(·) 0 2 4 5 5 6 7 7

Ví dụ r = 2

s = c ln 3 = 3,698 ≈ 4 Mức tối được giãn (1 → 2, 2 → 4). Mức sáng bị gộp: {3, 4} → 5 và {6, 7} → 7.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 37 / 71

![page 41](pdfimg_Bai_02/image-048.png)


<!-- Page 42 -->

## Ví dụ 5 × 5, 3 bit: logarit (2/2) Áp bảng tra lên F

Ảnh F Ảnh s = c ln(1 + r)

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 2 2 4 6 6

2 4 4 6 7

2 2 7 6 7

4 4 4 7 7

2 4 5 7 7 s 2 4 5 6 7 ∑

n(s) 6 7 1 4 7 25

µ ′ = 118 25 = 4,72, σ ′ = 1,91, H′ = 2,13 bit.

Ảnh sáng lên (µ từ 3,44 lên 4,72) nhưng σ

giảm và còn 5 mức. Mức 6 và điểm nhiễu 7

### gộp thành 7: nhiễu hoà vào vùng sáng.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 38 / 71

![page 42](pdfimg_Bai_02/image-049.png)


<!-- Page 43 -->

## Logarit: hiển thị phổ Fourier Ảnh thật 1: dải động lớn

Hình 11. Phổ biên độ |F(u, v)| có dải động tới nhiều bậc độ lớn: hiển thị tuyến tính chỉ thấy một chấm sáng ở tâm. Sau log(1 + |F|), cấu trúc phổ (các tia vuông góc với biên mạnh của ảnh) hiện ra đầy đủ.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 39 / 71

![page 43](pdfimg_Bai_02/image-050.png)

![page 43](pdfimg_Bai_02/image-051.png)


<!-- Page 44 -->

# Logarit ngược: vào, ra, các bước Ví dụ 5 × 5, 3 bit

Logarit ngược: s = e r/c − 1

Vào: ảnh f (L mức). Ra: ảnh g (nghịch đảo logarit: nén vùng tối, giãn vùng sáng). Các bước: Bước 1. c = (L − 1)/ lnL (c = 3,366 khi L = 8). Bước 2. LUT\[k\] = round ( e k/c − 1 ) . Bước 3. g(x, y) = LUT \[ f(x, y) \] . Ảnh s từ F

0 0 1 3 3

0 1 1 3 5

0 0 7 3 5

1 1 1 5 5

0 1 1 5 5

µ ′ = 2,28, σ ′ = 2,13, H′ = 2,12 bit.

r 0 1 2 3 4 5 6 7

e r/c − 1 0 0,35 0,81 1,44 2,28 3,42 4,94 7,00

s = round(·) 0 0 1 1 2 3 5 7

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 40 / 71

![page 44](pdfimg_Bai_02/image-052.png)


<!-- Page 45 -->

## Logarit và logarit ngược Ảnh thật 2: ảnh tối và ảnh sáng

Hình 12. Logarit làm lộ chi tiết vùng tối. Logarit ngược s = e r/c − 1 làm lộ chi tiết vùng sáng của ảnh bị thừa sáng.

### Chọn hàm theo vùng cần giãn: chi tiết ẩn trong vùng tối thì dùng logarit, ẩn trong vùng sáng thì

dùng logarit ngược hoặc γ > 1.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 41 / 71

![page 45](pdfimg_Bai_02/image-053.png)

![page 45](pdfimg_Bai_02/image-054.png)


<!-- Page 46 -->

### Kết thúc tiết 3 / 4 Tóm tắt và hỏi nhanh

Ta vừa học

- Biến đổi điểm s = T(r), cài đặt bằng bảng tra (LUT): tính T một lần cho mỗi mức xám.

- Âm bản s = 7 − r: µ

′ = 7 − µ = 3,56, σ và H không đổi.

- Logarit với c = 7/ ln 8 = 3,366: LUT = (0, 2, 4, 5, 5, 6, 7, 7), µ

′ = 4,72, giãn vùng tối, gộp vùng sáng. Logarit ngược làm điều ngược lại.

Hỏi nhanh (1–2 phút) 1) Áp dụng phép âm bản hai lần thì được ảnh nào? 2) Trong bảng tra logarit 3 bit ở trên, những mức nào bị gộp và hệ quả là gì?

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 42 / 71

![page 46](pdfimg_Bai_02/image-055.png)


<!-- Page 47 -->

# Phép biến đổi luỹ thừa (gamma) Định nghĩa

s = c rγ = (L−1) ( r L − 1 )γ , c = (L−1)1−γ

### Biến đổi luỹ thừa (gamma)

Vào: ảnh f (L mức), tham số γ > 0. Ra: ảnh g cùng cỡ. Các bước: Bước 1. c = (L − 1)1−γ (để L − 1 7→ L − 1). Bước 2. LUT\[k\] = round ( c kγ ) , k = 0, . . . , L − 1. Bước 3. g(x, y) = LUT \[ f(x, y) \] .

γ < 1: giãn vùng tối (nén gamma), ảnh sáng lên, γ = 1: đồng nhất, γ > 1: giãn vùng sáng, ảnh tối đi. Hình 13. Họ đường cong luỹ thừa với các γ khác nhau (thang \[0, 255\]).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 43 / 71

![page 47](pdfimg_Bai_02/image-056.png)

![page 47](pdfimg_Bai_02/image-057.png)


<!-- Page 48 -->

# Luỹ thừa: bảng tra 8 mức, ảnh 3 bit L = 8, c = 71−γ

Bảng 3. Bảng tra s = round ( 7(r/7)γ ) (giá trị thực rồi làm tròn).

r 0 1 2 3 4 5 6 7

γ = 0,5 thực 0 2,65 3,74 4,58 5,29 5,92 6,48 7 γ = 0,5 0 3 4 5 5 6 6 7 γ = 1 0 1 2 3 4 5 6 7 γ = 2 thực 0 0,14 0,57 1,29 2,29 3,57 5,14 7 γ = 2 0 0 1 1 2 4 5 7

Ví dụ r = 3

γ = 0,5: s = 7 √ 3/7 = 7 · 0,6547 = 4,58 ≈ 5 γ = 2: s = 7 (3/7)2 = 7 · 0,1837 = 1,29 ≈ 1 Hình 14. Bảng tra rời rạc (bậc thang) và đường cong liên tục.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 44 / 71

![page 48](pdfimg_Bai_02/image-058.png)

![page 48](pdfimg_Bai_02/image-059.png)


<!-- Page 49 -->

## Ví dụ 5 × 5, 3 bit: gamma γ = 0,5 Nén gamma: ảnh sáng lên

Ảnh F Ảnh s = 7 √ r/7

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 3 3 4 6 6

3 4 4 6 6

3 3 7 6 6

4 4 4 6 6

3 4 5 6 6

### Thay số

r = 2: 7 √ 2/7 = 3,74 ≈ 4.

r = 5: 7 √ 5/7 = 5,92 ≈ 6. r = 7: 7 √ 1 = 7.

s 3 4 5 6 7

n(s) 6 7 1 10 1

µ ′ = 4,72, σ ′ = 1,31, H′ = 1,91 bit.

µ tăng nhưng σ giảm (2,12 → 1,31): mức 5 và 6 gộp (10 điểm mức 6), biên giữa y = 2 và y = 3 chỉ còn lệch ≤ 2 mức.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 45 / 71

![page 49](pdfimg_Bai_02/image-060.png)


<!-- Page 50 -->

## Ví dụ 5 × 5, 3 bit: gamma γ = 2 Giãn gamma: ảnh tối đi

Ảnh F Ảnh s = 7(r/7)2

1 1 2 5 5

1 2 2 5 6

1 1 7 5 6

2 2 2 6 6

1 2 3 6 6 0 0 1 4 4

0 1 1 4 5

0 0 7 4 5

1 1 1 5 5

0 1 1 5 5

### Thay số

r = 1: 7/49 = 0,14 ≈ 0. r = 5: 7 · (5/7)2 = 3,57 ≈ 4. r = 3: 1,29 ≈ 1 (cùng mức với r = 2).

s 0 1 4 5 7

n(s) 6 8 4 6 1

µ ′ = 2,44, σ ′ = 2,21, H′ = 2,12 bit.

Ảnh tối đi (µ từ 3,44 xuống 2,44), mức 1 về 0, mức 2, 3 gộp thành 1, điểm nhiễu 7 nổi bật hơn (cao hơn nền 6–7 mức).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 46 / 71

![page 50](pdfimg_Bai_02/image-061.png)


<!-- Page 51 -->

## Gamma cho ảnh quá tối Ảnh thật 3: nén gamma γ < 1

Hình 15. Cảnh phóng tên lửa ban đêm. Giảm γ dần làm lộ giàn phóng và nền trời. Histogram dịch sang phải. Quá nhỏ (γ = 0,3) làm ảnh bị bạc, mất tương phản.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 47 / 71

![page 51](pdfimg_Bai_02/image-062.png)

![page 51](pdfimg_Bai_02/image-063.png)


<!-- Page 52 -->

4

# Hiệu chỉnh gamma

Gamma của màn hình, mã hoá gamma, sRGB và cái bẫy khi xử lý ảnh


<!-- Page 53 -->

# Màn hình có đáp ứng phi tuyến Gamma hiển thị

Hình 16. Màn hình phát ra ánh sáng Era ≈ V 2,2 . Dữ liệu tuyến tính gửi thẳng ra màn hình trông tối. Ta mã hoá trước bằng V = E1/2,2 để bù, và hai phép biến đổi triệt tiêu nhau.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 48 / 71

![page 53](pdfimg_Bai_02/image-064.png)

![page 53](pdfimg_Bai_02/image-065.png)


<!-- Page 54 -->

## Mã hoá gamma và chuẩn sRGB Vì sao lưu ảnh dạng mã hoá gamma

### Mã hoá gamma (xấp xỉ)

V = E 1/γ , E = V γ , γ ≈ 2,2

Chuẩn sRGB dùng đoạn thẳng gần 0 và luỹ thừa 1/2,4 ở phần còn lại:

V = { 12,92 E, E ≤ 0,0031308

1,055 E 1/2,4 − 0,055, E > 0,0031308 Hình 17. Lượng tử hoá 4 bit vùng tối (ánh sáng ≤ 25%): mã hoá gamma cho nhiều mức hơn nên bớt hiện tượng phân dải giả.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 49 / 71

![page 54](pdfimg_Bai_02/image-066.png)

![page 54](pdfimg_Bai_02/image-067.png)


<!-- Page 55 -->

## Mã hoá gamma: vào, ra, các bước Ví dụ 5 × 5, 3 bit

### Mã hoá và giải mã gamma

Vào: ảnh tuyến tính E (tỉ lệ với ánh sáng), Emax, γ ≈ 2,2. Ra: ảnh mã hoá V (hoặc ngược lại). Mã hoá: Bước 1. l = E/Emax ∈ \[0, 1\]. Bước 2. v = l 1/γ . Bước 3. V = round(Emax v). Giải mã: l = (V /Emax) γ . Coi F là ảnh tuyến tính 3 bit (Emax = 7), ảnh mã hoá V :

3 3 4 6 6

3 4 4 6 7

3 3 7 6 7

4 4 4 7 7

3 4 5 7 7

µ = 4,96: mã hoá gamma làm sáng, dành nhiều mức cho vùng tối.

r 0 1 2 3 4 5 6 7

l = r/7 0 0,143 0,286 0,429 0,571 0,714 0,857 1 7 l 1/2,2 0 2,89 3,96 4,76 5,43 6,01 6,53 7 V = round(·) 0 3 4 5 5 6 7 7

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 50 / 71

![page 55](pdfimg_Bai_02/image-068.png)


<!-- Page 56 -->

# Bẫy gamma khi xử lý ảnh Chú ý

Hình 18. Trung bình hai điểm đen và trắng: tính trên giá trị mã cho 128 (quá tối), tính đúng trên ánh sáng cho 186.

### Giá trị trong tệp đã mã hoá gamma

Trung bình, thu nhỏ ảnh, làm mờ, trộn ảnh đều giả định cường độ tuyến tính. Cần giải mã gamma trước: ( a γ+b γ 2 )1/γ thay vì a+b 2 .

Ví dụ a = 0, b = 255: 0,5 1/2,2

- 255 ≈ 186 chứ

không phải 127,5.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 51 / 71

![page 56](pdfimg_Bai_02/image-069.png)

![page 56](pdfimg_Bai_02/image-070.png)


<!-- Page 57 -->

## Bẫy gamma trên F: trung bình hai điểm kề Hàng x = 2: 1 và 7

Hàng x = 2 của F (giá trị mã, γ = 2,2)

1 1 7 5 6

Hai điểm kề f(2, 1) = 1 và f(2, 2) = 7 (lọc trung bình, thu nhỏ ảnh...). Hai cách tính trung bình

Sai (trên giá trị mã): 1 + 7 2 = 4.

Đúng (trên ánh sáng): Bước 1. Giải mã: l1 = 7(1/7)2,2 = 0,10, l2 = 7. Bước 2. Trung bình: ¯l = (0,10 + 7)/2 = 3,55. Bước 3. Mã hoá lại: V = 7(3,55/7)1/2,2 = 5,14 ≈ 5.

Chênh 1 mức trên thang 7 (ảnh 8 bit, cặp 0 và 255: 127,5 so với 186). Xử lý tuyến tính cần giải mã gamma trước, mã hoá lại sau.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 52 / 71

![page 57](pdfimg_Bai_02/image-071.png)


<!-- Page 58 -->

5

# Tổng kết

So sánh các phép biến đổi, hỏi nhanh, tóm tắt và bài tập


<!-- Page 59 -->

## Tổng hợp bảng tra 8 mức Kết quả trên F

Phép biến đổi LUT: s ứng với r = 0, . . . , 7 µ ′ σ ′ H′ Mức

Gốc s = r 0 1 2 3 4 5 6 7 3,44 2,12 2,30 6 Âm bản 7 − r 7 6 5 4 3 2 1 0 3,56 2,12 2,30 6

Logarit c ln(1+r) 0 2 4 5 5 6 7 7 4,72 1,91 2,13 5 Logarit ngược e r/c−1 0 0 1 1 2 3 5 7 2,28 2,13 2,12 5 Gamma γ = 0,5 0 3 4 5 5 6 6 7 4,72 1,31 1,91 5 Gamma γ = 2 0 0 1 1 2 4 5 7 2,44 2,21 2,12 5 Mã hoá gamma 1/2,2 0 3 4 5 5 6 7 7 4,96 1,59 2,13 5

Âm bản chỉ đổi chỗ mức xám nên σ và H không đổi. Các phép còn lại gộp mức (H′ giảm, số mức giảm) và đều không thể đảo ngược sau khi làm tròn.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 53 / 71

![page 59](pdfimg_Bai_02/image-072.png)


<!-- Page 60 -->

### Hỏi nhanh Biến đổi điểm

1. Áp dụng hai lần phép âm bản thì ảnh thế nào? Còn áp dụng gamma γ1 rồi γ2? 2. Ảnh bị cháy sáng nên dùng γ lớn hơn hay nhỏ hơn 1? Vì sao? 3. Vì sao biến đổi điểm không thể làm ảnh nhoè trở nên sắc nét thực sự? 4. Hai điểm ảnh r = 100 và r = 101 có thể cho cùng một s không? Khi nào?

5. Trên F với γ = 0,5, hai mức 5 và 6 cùng ra 6: hệ quả với biên giữa y = 2 và y = 3?

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 54 / 71

![page 60](pdfimg_Bai_02/image-073.png)


<!-- Page 61 -->

### Tóm tắt bài Ghi nhớ

■ Tăng cường ảnh cải thiện thị giác. Khôi phục ảnh ước lượng ảnh gốc. Có hai miền xử lý: không gian và tần số.

■ Chỉ số không tham chiếu: µ (sáng), σ (tương phản), H (thông tin), G (sắc nét). Có tham chiếu: MSE, PSNR (với MAX = L − 1), SSIM. PSNR không phản ánh cấu trúc. Trên F: µ = 3,44, σ = 2,12, H = 2,30, G = 1,53. ■ Biến đổi điểm s = T(r): lập bảng tra L mức rồi tra, ảnh 3 bit cho bảng 8 mức tính tay được.

■ Âm bản s = L−1−r (bảo toàn σ, H), logarit c ln(1 +r) giãn vùng tối, luỹ thừa c rγ điều chỉnh bằng γ, làm tròn gộp mức, không đảo ngược được. ■ Ảnh trong tệp thường đã mã hoá gamma. Xử lý tuyến tính cần giải mã trước.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 55 / 71

![page 61](pdfimg_Bai_02/image-074.png)


<!-- Page 62 -->

## Bài tập Tự luyện

Bài tập

1. Ảnh 3 bit 

  0 1 2 3 4 5 6 7 7 

 : tìm ảnh âm bản, tính µ và σ 2 của ảnh gốc và ảnh âm bản.

2. Lập bảng tra s = round(c ln(1 + r)) cho ảnh 3 bit với c = 7/ ln 8. Mức nào bị gộp? 3. Với γ = 2,2, ảnh 8 bit có r = 100: tính s = 255(r/255)γ và giá trị mã hoá 255(r/255)1/γ . 4. Hai ảnh f = \[ 100 150 200 250 \] , ˆf = \[ 102 148 205 245 \] : tính MSE và PSNR.

5. Hai điểm ảnh mã hoá gamma (γ = 2,2) có giá trị 50 và 200. Tìm giá trị mã hoá của điểm trung bình đúng về ánh sáng. 6. (Lập trình) So sánh logarit và gamma trên một ảnh tối, báo cáo µ, σ, H, G.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 56 / 71

![page 62](pdfimg_Bai_02/image-075.png)


<!-- Page 63 -->

# Đáp số bài tập Kiểm tra

1. Âm bản 

  7 6 5 4 3 2 1 0 0 

 , µ = 35/9 = 3,89 (gốc), 3,11

(âm bản), σ 2 = 21 − 3,892 = 5,88 cho cả hai.

2. s = {0, 2, 4, 5, 5, 6, 7, 7}: gộp {3, 4} → 5 và {6, 7} → 7.

3. s = 255(0,392)2,2 ≈ 33, giá trị mã 255(0,392)1/2,2 ≈ 167. 4. d = {2, −2, 5, −5}, ∑ d 2 = 58, MSE = 14,5, PSNR = 10 log10(65025/14,5) ≈ 36,5 dB.

5. L = 1 2 \[ (50/255)2,2 + (200/255)2,2 \] = 0,3069, mã = 255 · L 1/2,2 ≈ 149 (không phải 125).

6. Thực hiện bằng đoạn mã ở khung Mã nguồn trong phụ lục.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 57 / 71

![page 63](pdfimg_Bai_02/image-076.png)


<!-- Page 64 -->

## Tài liệu tham khảo Đọc thêm

1. Đinh Phú Hùng, Nguyễn Huy Đức, Giáo trình Xử lý ảnh số, NXB Bách khoa Hà nội, 2022. 2. R. C. Gonzalez, R. E. Woods, Digital Image Processing, 4th ed., Pearson, 2018. 3. Z. Wang, A. C. Bovik, H. R. Sheikh, E. P. Simoncelli, “Image quality assessment: from error visibility to structural similarity”, IEEE Trans. Image Processing, 13(4), 2004. 4. C. Poynton, Digital Video and HD: Algorithms and Interfaces, 2nd ed., Morgan Kaufmann, 2012.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 58 / 71

![page 64](pdfimg_Bai_02/image-077.png)


<!-- Page 65 -->

# Cảm ơn các bạn đã

# lắng nghe

Câu hỏi và thảo luận TS. Đinh Phú Hùng | Bộ môn Mạng và An toàn thông tin Trường Đại học Thủy lợi | hungdp@tlu.edu.vn


<!-- Page 66 -->

6

# Phụ lục

Tự đọc thêm


<!-- Page 67 -->

# Tính các chỉ số bằng code và kiểm chứng Python

import numpy as np F = np.array(\[\[1,1,2,5,5\],\[1,2,2,5,6\], \[1,1,7,5,6\],\[2,2,2,6,6\], \[1,2,3,6,6\]\]) mu = F.mean() # do sang var = F.var() # tuong phan n = np.bincount(F.ravel(), minlength=8) p = n\[n > 0\] / F.size H = ‐(p \* np.log2(p)).sum() # entropy gx = np.zeros(F.shape); gy = gx.copy() gx\[:, :‐1\] = np.diff(F, axis=1) gy\[:‐1, :\] = np.diff(F, axis=0) G = np.hypot(gx, gy).mean() # sac net Chỉ số F (0–7) F/7 (\[0, 1\])

µ 3,44 0,4914 σ 2 4,4864 0,0916

σ 2,118 0,3026

### H (bit) 2,297 2,297

G 1,530 0,2186

H không đổi khi đổi thang vì chỉ phụ thuộc xác suất, µ, σ, G chia 7, σ 2

### chia

49.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 59 / 71

![page 67](pdfimg_Bai_02/image-078.png)


<!-- Page 68 -->

## Đọc giá trị PSNR Thang kinh nghiệm

Bảng 4. Mức PSNR thường gặp với ảnh 8 bit (kinh nghiệm).

PSNR (dB) Chất lượng cảm nhận

> 40 Rất tốt, khó phân biệt 30–40 Tốt 20–30 Chấp nhận được

< 20 Kém, thấy rõ sai khác

Mỗi lần MSE giảm 10 lần, PSNR tăng 10 dB. Bảng 5. Cùng MSE, MAX khác thì PSNR khác.

Ảnh MAX MSE PSNR

### 8 bit 255 1 48,13 dB

### 3 bit 7 1 16,90 dB

Ảnh 3 bit có thang hẹp nên cùng sai số tuyệt đối cho PSNR thấp hơn nhiều: chỉ so PSNR giữa các ảnh cùng độ sâu bit.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 60 / 71

![page 68](pdfimg_Bai_02/image-079.png)


<!-- Page 69 -->

## Logarit: ví dụ 8 bit L = 256, c = 45,99

Ảnh r Ảnh s = c ln(1 + r)

250 126 40

39 10 240

20 245 30 254 223 171

170 110 252

140 253 158 Ví dụ r = 40

s = 45,99·ln 41 = 45,99·3,714 = 170,8 ≈ 171

### Nhận xét

Vùng tối 10, 20, 30, 39, 40 thành 110, 140, 158, 170, 171: được trải rộng. Vùng sáng 240, 245, 250 thành 252, 253, 254: bị nén.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 61 / 71

![page 69](pdfimg_Bai_02/image-080.png)


<!-- Page 70 -->

# Vai trò của hằng số c Luỹ thừa

Hình 19. Với r chuẩn hoá, c > 1 làm đường cong cắt trần tại 255 (mất chi tiết vùng sáng), c < 1 làm ảnh tối đi. Thực hành: chọn c = 1 và để γ điều khiển.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 62 / 71

![page 70](pdfimg_Bai_02/image-081.png)

![page 70](pdfimg_Bai_02/image-082.png)


<!-- Page 71 -->

## Luỹ thừa: ví dụ 3 × 3, 8 bit γ = 0,3, c = 1

Ảnh r Ảnh s = 255(r/255)0,3

250 126 40

39 10 240

20 245 30 253 206 146

145 97 250

119 252 134 Ví dụ r = 40

40 255 = 0,1569. 0,15690,3 = 0,5737 s = 255 · 0,5737 = 146,3 ≈ 146

### So với logarit

Cùng ảnh, r = 40 cho 171 (logarit) và 146 (gamma 0,3): gamma nén vùng tối nhẹ hơn nhưng điều chỉnh được.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 63 / 71

![page 71](pdfimg_Bai_02/image-083.png)


<!-- Page 72 -->

## Gamma cho ảnh quá sáng Ảnh thật 4: giãn gamma γ > 1

Hình 20. Ảnh thừa sáng, chi tiết vùng sáng bị ”cháy”. Tăng γ làm lộ lại chi tiết. γ = 4 làm tối quá mức.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 64 / 71

![page 72](pdfimg_Bai_02/image-084.png)

![page 72](pdfimg_Bai_02/image-085.png)


<!-- Page 73 -->

## Gamma cho ảnh y khoa Ảnh thật 5: võng mạc thiếu sáng

Hình 21. Ảnh đáy mắt thiếu sáng (kênh xanh lục). Nén gamma làm hiện rõ mạch máu nhỏ và đĩa thị giác. Histogram được dịch khỏi vùng tối.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 65 / 71

![page 73](pdfimg_Bai_02/image-086.png)

![page 73](pdfimg_Bai_02/image-087.png)


<!-- Page 74 -->

## Chọn γ như thế nào? Thỏa hiệp

Hình 22. Trái: độ sáng µ và tương phản σ của ảnh tối theo γ. Phải: số mức xám phân biệt còn lại sau biến đổi (8 bit) giảm khi γ rời xa 1.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 66 / 71

![page 74](pdfimg_Bai_02/image-088.png)

![page 74](pdfimg_Bai_02/image-089.png)


<!-- Page 75 -->

## Chọn γ: vào, ra, các bước Thử và đo trên F

Chọn γ theo độ sáng đích

Vào: ảnh f, độ sáng mong muốn µ ∗ (thường L/2). Ra: γ và ảnh g. Các bước: Bước 1. m = µ/(L − 1), m∗ = µ ∗ /(L − 1). Bước 2. Lấy γ = ln m∗ / ln m để mγ = m∗ . Bước 3. Lập LUT, áp lên ảnh, tính µ ′ , σ ′ và số mức xám còn lại. Bước 4. Nếu σ ′ giảm quá nhiều hay mất nhiều mức: tăng γ về 1 (thử lại). Trên F: m = 3,44 7 = 0,4914, m∗ = 3,5 7 = 0,5:

γ = ln 0,5 ln 0,4914 = −0,6931 −0,7102 = 0,98 ≈ 1.

F đã cân bằng sáng nên không cần chỉnh. Thử ba ứng viên:

γ µ ′ σ ′ Số mức

0,5 4,72 1,31 5 1 3,44 2,12 6 2 2,44 2,21 5

Bộ ba (µ ′ , σ ′ , số mức) là thước đo. γ = 1 giữ nguyên 6 mức.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 67 / 71

![page 75](pdfimg_Bai_02/image-090.png)


<!-- Page 76 -->

# Logarit hay gamma? So sánh

Logarit Luỹ thừa

Tham số Chỉ c γ và c Điều khiển Cố định Linh hoạt Độ giãn ở r = 0 Hữu hạn (≈ 46) Vô hạn nếu γ < 1 Dùng khi Dải động rất lớn (phổ) Tăng cường, hiệu chỉnh Hình 23. Ảnh tối: logarit và gamma 0,4 cho độ sáng khác nhau.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 68 / 71

![page 76](pdfimg_Bai_02/image-091.png)

![page 76](pdfimg_Bai_02/image-092.png)


<!-- Page 77 -->

# Mã nguồn: ba phép biến đổi cơ bản Python, MATLAB

import numpy as np, cv2 f = cv2.imread("anh.png", 0) # 8 bit r = np.arange(256, dtype=np.float64) # am ban neg = 255 ‐ f # logarit, c = 255/ln(256) c = 255 / np.log(256) lut = np.uint8(np.round(c\*np.log1p(r))) lg = cv2.LUT(f, lut) # luy thua (gamma) g = 0.4 lut = np.uint8(np.round(255\*(r/255)\*\*g)) out = cv2.LUT(f, lut) f = imread('anh.png'); neg = imcomplement(f); % am ban c = 255/log(256); lg = uint8(c\*log(1+double(f))); out = imadjust(f,\[\],\[\],0.4);% gamma

### Dùng LUT khi ảnh lớn hoặc cần xử lý

### video: chi phí độc lập với số điểm ảnh.

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 69 / 71

![page 77](pdfimg_Bai_02/image-093.png)


<!-- Page 78 -->

# Bài tập: ma trận 5 × 5, 3 bit Ảnh K

Ảnh K (L = 8)

0 0 1 2 2

0 1 2 3 3

1 2 4 5 5

2 3 5 6 7

2 3 6 7 7

### Bài 7

(a) Lập histogram nk, tính µ, σ 2 và entropy H của K. (b) Tìm ảnh âm bản 7 − K, kiểm tra µ ′ = 7 − µ và σ ′ = σ. (c) Lập bảng tra logarit (c = 7/ ln 8) và gamma γ = 2, viết hai ma trận kết quả. (d) Kˆ = min(K + 1, 7) (tăng sáng, chặn tại 7): tính MSE và PSNR của Kˆ so với K (MAX = 7).

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 70 / 71

![page 78](pdfimg_Bai_02/image-094.png)


<!-- Page 79 -->

# Đáp số bài 7 Ảnh K

(a) ∑ nk = (3, 3, 6, 4, 1, 3, 2, 3) cho k = 0, . . . , 7, K = 79. µ = 79/25 = 3,16. S2 = 373, σ 2 = 373/25 − 3,162 = 4,93. H ≈ 2,86 bit.

(b) µ ′ = 3,84 = 7 − 3,16 ✓. σ ′2 = 4,93.

(c) LUT log = (0, 2, 4, 5, 5, 6, 7, 7), µ = 4,32. LUT

γ=2 = (0, 0, 1, 1, 2, 4, 5, 7), µ = 2,20.

(d) 22 điểm tăng 1 (3 điểm 7 bị chặn): MSE = 22/25 = 0,88, PSNR = 10 log10(49/0,88) ≈ 17,46 dB. Âm bản Logarit Gamma 2

7 7 6 5 5 7 6 5 4 4 6 5 3 2 2 5 4 2 1 0 5 4 1 0 0 0 0 2 4 4 0 2 4 5 5 2 4 5 6 6 4 5 6 7 7 4 5 7 7 7 0 0 0 1 1 0 0 1 1 1 0 1 2 4 4 1 1 4 5 7 1 1 5 7 7

Xử lý ảnh số | Biến đổi điểm | TS. Đinh Phú Hùng, Bộ môn Mạng và An toàn thông tin 71 / 71

![page 79](pdfimg_Bai_02/image-095.png)

