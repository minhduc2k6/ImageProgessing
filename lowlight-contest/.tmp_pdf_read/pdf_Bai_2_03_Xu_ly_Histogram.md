<!-- Page 1 -->

### NÂNG CAO CHẤT LƯỢNG ẢNH

### (MIỀN KHÔNG GIAN)

Giảng Viên: TS. Đinh Phú Hùng Bộ môn: Mạng và An toàn thông tin Email: hungdp@tlu.edu.vn

07/2024 1 / 75


<!-- Page 2 -->

## Nội Dung

1 Tổng quan về nâng cao chất lượng ảnh

2 Xử lý Histogram

2 / 75

![page 2](pdfimg_Bai_2_03_Xu_ly_Histogram/image-001.png)

![page 2](pdfimg_Bai_2_03_Xu_ly_Histogram/image-002.png)


<!-- Page 3 -->

### Tổng quan về nâng cao chất lượng ảnh

Nâng cao chất lượng ảnh là bước cần thiết trong xử lý ảnh nhằm hoàn thiện một số đặc tính của ảnh. Nâng cao chất lượng ảnh gồm hai giai đoạn khác nhau: tăng cường ảnh và khôi phục ảnh. Mục đích nhằm hoàn thiện các đặc tính của ảnh như:

- Tăng độ tương phản, điều chỉnh mức xám của ảnh.

- Lọc nhiễu, hay làm trơn ảnh.

- Làm nổi biên ảnh.

3 / 75

![page 3](pdfimg_Bai_2_03_Xu_ly_Histogram/image-003.png)

![page 3](pdfimg_Bai_2_03_Xu_ly_Histogram/image-004.png)

![page 3](pdfimg_Bai_2_03_Xu_ly_Histogram/image-005.png)


<!-- Page 4 -->

### Xử lý Histogram

Cân bằng Histogram. Khớp Histogram (Histogram Matching). Xử Lý Histogram cục bộ.

4 / 75

![page 4](pdfimg_Bai_2_03_Xu_ly_Histogram/image-006.png)

![page 4](pdfimg_Bai_2_03_Xu_ly_Histogram/image-007.png)

![page 4](pdfimg_Bai_2_03_Xu_ly_Histogram/image-008.png)


<!-- Page 5 -->

### Cân bằng Histogram

Histogram của một ảnh với mức xám trong khoảng từ \[0, L-1\] là một hàm rời rạc h(rk ) = nk , trong đó rk là mức xám thứ k và nk là số lượng pixel trong ảnh có mức xám rk . Histogram là một đồ thị biểu diễn độ sáng của một bức ảnh với trục hoành là độ sáng và trục tung là số lượng điểm ảnh ở độ sáng tương ứng. Histogram thường được chuẩn hóa. Với n là tổng số pixels của ảnh, histogram chuẩn hóa được tính qua biểu thức:

p(rk ) = h(rk ) n = nk n Có thể coi p(rk ) là hàm mật độ xác suất của rk , cho biết khả năng xuất hiện tương ứng của từng giá trị mức xám. 5 / 75

![page 5](pdfimg_Bai_2_03_Xu_ly_Histogram/image-009.png)

![page 5](pdfimg_Bai_2_03_Xu_ly_Histogram/image-010.png)

![page 5](pdfimg_Bai_2_03_Xu_ly_Histogram/image-011.png)

![page 5](pdfimg_Bai_2_03_Xu_ly_Histogram/image-012.png)


<!-- Page 6 -->

## Cân bằng Histogram

Ảnh và biểu đồ Histogram tương ứng:

Chú ý: Lệnh imhist(I) dùng để vẽ Histogram của ảnh trong matlab 6 / 75

![page 6](pdfimg_Bai_2_03_Xu_ly_Histogram/image-013.png)


<!-- Page 7 -->

### Cân bằng Histogram

Ảnh quá sáng và biểu đồ Histogram tương ứng:

7 / 75

![page 7](pdfimg_Bai_2_03_Xu_ly_Histogram/image-014.png)


<!-- Page 8 -->

### Cân bằng Histogram

Ảnh quá tối và biểu đồ Histogram tương ứng:

8 / 75

![page 8](pdfimg_Bai_2_03_Xu_ly_Histogram/image-015.png)


<!-- Page 9 -->

### Cân bằng Histogram

Ảnh có độ tương phản thấp và biểu đồ Histogram tương ứng:

9 / 75

![page 9](pdfimg_Bai_2_03_Xu_ly_Histogram/image-016.png)


<!-- Page 10 -->

### Cân bằng Histogram

Ảnh có độ tương phản thấp và biểu đồ Histogram tương ứng:

10 / 75

![page 10](pdfimg_Bai_2_03_Xu_ly_Histogram/image-017.png)


<!-- Page 11 -->

### Cân bằng Histogram

Mục đích cân bằng histogram là đưa ra một ảnh có mức xám được phân bố đồng đều. Kỹ thuật “cân bằng histogram” có thể cải thiện chất lượng ảnh tự động mà không cần làm thủ công với chức năng co/giãn mức xám. Ý tưởng: Tối ưu hàm Entropy của ảnh để tìm hàm phân phối xác

suất của các điểm ảnh.Từ đó xác định hàm biến đổi g = T(f) áp dụng cho từng pixel của ảnh f(x,y).

11 / 75

![page 11](pdfimg_Bai_2_03_Xu_ly_Histogram/image-018.png)

![page 11](pdfimg_Bai_2_03_Xu_ly_Histogram/image-019.png)

![page 11](pdfimg_Bai_2_03_Xu_ly_Histogram/image-020.png)


<!-- Page 12 -->

### Cân bằng Histogram

Cho ảnh I có kích thước MxN có L mức xám. Giả sử các mức xám ri là liên tục trong khoảng \[0, L-1\]. Gọi p(r) và p(s) lần lượt là các hàm phân phối xác suất của ảnh trước và sau khi cân bằng. Hàm đo lượng thông tin của ảnh I (Entropy) được tính như sau:

E = − Z L−1

0 p(r) ∗ log2(p(r))dr = − 1 ln(2) Z L−1

0 p(r) ∗ ln(p(r))dr

Với p(r) là hàm phân phối xác suất thỏa mãn điều kiện sau:

Z L−1

0 p(r)dr = 1

12 / 75


<!-- Page 13 -->

## Cân bằng Histogram

Để tìm p(s) cho ảnh sau khi cân bằng, áp dụng phương pháp nhân tử Lagrange để tối ưu cho hàm Entropy có ràng buộc điều kiện: Bước 1: Thêm một biến nhân tử Lagrange α và định nghĩa một hàm Lagrange F(p(r), α) như sau:

F(p(r), α) = − Z L−1

0 p(r) ∗ ln(p(r))dr + α ∗ ( Z L−1

0 p(r)dr − 1)

Bước 2: Thực hiện tính đạo hàm riêng theo p(r) và α ta thu được kết quả như sau: ∂F(p(r), α) ∂p(r) = −(ln(p(r)) +1) +α, ∂F(p(r), α) ∂α = Z L−1

0 p(r)dr −1 13 / 75

![page 13](pdfimg_Bai_2_03_Xu_ly_Histogram/image-021.png)

![page 13](pdfimg_Bai_2_03_Xu_ly_Histogram/image-022.png)


<!-- Page 14 -->

## Cân bằng Histogram

Bước 3: Giải các phương trình thu được ở bước 2, ta thu được các kết quả sau:

p(r) = e (α−1)

α = 1 − ln(L − 1) Từ đó ta rút ra được giá trị của p(r) tối ưu chính là p(s):

p(s) = 1 L − 1 Như vậy, hàm phân phối xác suất p(s) của ảnh sau khi cân bằng chính là phân phối đồng nhất (Uniform distribution). 14 / 75

![page 14](pdfimg_Bai_2_03_Xu_ly_Histogram/image-023.png)


<!-- Page 15 -->

### Cân bằng Histogram

Mặt khác, từ lý thuyết xác suất thống kê ta có:

p(r)dr = p(s)ds

ds dr = p(r) p(s) = p(r) (1/(L − 1)) Do s = T(r) nên:

dT(r) dr = (L − 1) ∗ p(r)

T(rk ) = (L − 1) ∗ Z k

0 p(r)dr

15 / 75


<!-- Page 16 -->

## Cân bằng Histogram

Áp dụng trong trường hợp biến ri là rời rạc, ta có hàm chuyển đổi T(rk ) xác định như sau:

T(rk ) = round((L − 1) ∗ X k

i=0 pi(r)) = round((L − 1) ∗ cdfk (pk ))

Trong đó cdfk (pk ) là hàm phân phối tích lũy (Cumulative distribution function) đến k theo các xác suất.

16 / 75


<!-- Page 17 -->

## Cân bằng Histogram

Ta có thể áp dụng chuẩn hóa Min-max đối với hàm cdfk , hàm T(rk ) khi đó được viết lại như sau:

T(rk ) = round((L − 1) ∗ cdfk (pk ) − cdfmin(p) cdfmax (p) − cdfmin(p) )

Trong trường hợp tổng tích lũy cdf được tính theo số lần suất hiện của các mức xám. Khi đó T(rk ) cũng được viết lại như sau:

T(rk ) = round((L − 1) ∗ cdfk (nk ) − cdfmin(n) cdfmax (n) − cdfmin(n) )

Chú ý: cdfmax (p) = 1, cdfmax (n) = MxN 17 / 75

![page 17](pdfimg_Bai_2_03_Xu_ly_Histogram/image-024.png)


<!-- Page 18 -->

## Cân bằng Histogram

Cho ảnh I có kích thước MxN. Các bước thực hiện cân bằng Histogram cho ảnh I với số mức xám mới là L như sau: Bước 1: Thống kê được số lượng các pixel nk tương ứng đối với từng mức xám rk . Bước 2: Tính các hàm phân bố tĩch lũy cho (cdf) các điểm ảnh có

mức xám nhỏ hơn hoặc bằng k: cdf (rk ) = X k

i=0 ni .

Bước 3: Tính giá trị các pixel mới sk theo công thức sau:

sk = round( cdf (rk ) − cdfmin M ∗ N − cdfmin ∗ (L − 1))

18 / 75

![page 18](pdfimg_Bai_2_03_Xu_ly_Histogram/image-025.png)

![page 18](pdfimg_Bai_2_03_Xu_ly_Histogram/image-026.png)

![page 18](pdfimg_Bai_2_03_Xu_ly_Histogram/image-027.png)


<!-- Page 19 -->

## Cân bằng Histogram

Ảnh và đồ thị histogram sau khi cân bằng:

Chú ý: Lệnh H = histeq(I) dùng để cân bằng histogram của ảnh. 19 / 75

![page 19](pdfimg_Bai_2_03_Xu_ly_Histogram/image-028.png)


<!-- Page 20 -->

### Cân bằng Histogram

Cho ảnh I được biểu diễn bởi ma trận như hình dưới. Hãy thực hiện cân bằng Histogram của ảnh I với số mức xám mới bằng 4.

20 / 75

![page 20](pdfimg_Bai_2_03_Xu_ly_Histogram/image-029.png)


<!-- Page 21 -->

### Cân bằng Histogram

Bảng tính toán như sau:

Kết quả sau khi cân bằng Histogram:

21 / 75

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 22 -->

### Cân bằng Histogram

Bài tập: Cho ảnh I như hình vẽ. Hãy thực hiện: Vẽ đồ thị Histogram của ảnh I. Cân bằng Histogram của ảnh I với mức xám mới là 10. Vẽ đồ thị Histogram của ảnh I sau khi cân bằng.

22 / 75

![page 22](pdfimg_Bai_2_03_Xu_ly_Histogram/image-030.png)

![page 22](pdfimg_Bai_2_03_Xu_ly_Histogram/image-031.png)

![page 22](pdfimg_Bai_2_03_Xu_ly_Histogram/image-032.png)

![page 22](pdfimg_Bai_2_03_Xu_ly_Histogram/image-033.png)


<!-- Page 23 -->

### Cân bằng Histogram

Bảng tính toán như sau:

Kết quả sau khi cân bằng Histogram:

23 / 75

<!-- Image omitted -->

<!-- Image omitted -->


<!-- Page 24 -->

### Histogram Matching

Cân bằng Histogram không phải lúc nào cũng hiệu quả trong mọi trường hợp. Quan sát hình ảnh sau khi áp dụng phương pháp cân bằng Histogram.

Hình ảnh trước và sau khi cân bằng Histogram

24 / 75

![page 24](pdfimg_Bai_2_03_Xu_ly_Histogram/image-034.png)


<!-- Page 25 -->

### Histogram Matching

Biểu đồ Histogram của 2 ảnh trước và sau khi cân bằng

25 / 75

![page 25](pdfimg_Bai_2_03_Xu_ly_Histogram/image-035.png)


<!-- Page 26 -->

## Histogram Matching

Ảnh và biểu đồ Histogram tương ứng. 26 / 75

![page 26](pdfimg_Bai_2_03_Xu_ly_Histogram/image-036.png)


<!-- Page 27 -->

## Histogram Matching

Cho I2 là ảnh tham chiếu và ảnh I1 cần cân bằng giống với Histogram của I2. Gọi p(ri) là hàm phân phối xác suất các mức xám của ảnh I1 và p(zi) là hàm phân phối xác suất các mức xám của ảnh I2, ri , zi ∈ \[0, L − 1\]. Mục tiêu cần tìm một hàm biến đổi X để zk = X(rk ). Ý tưởng: Cân bằng Histogram của ảnh thứ nhất (sk = T(rk )) Cân bằng Histogram của ảnh thứ hai (tk = G(zk )) Do (sk = tk ) nên ta có zk = G −1 (T(rk ))

27 / 75

![page 27](pdfimg_Bai_2_03_Xu_ly_Histogram/image-037.png)

![page 27](pdfimg_Bai_2_03_Xu_ly_Histogram/image-038.png)

![page 27](pdfimg_Bai_2_03_Xu_ly_Histogram/image-039.png)


<!-- Page 28 -->

## Histogram Matching

Các bước thực hiện cân bằng ảnh I1 theo một biểu đồ Histogram của ảnh I2 như sau. Bước 1: Cân bằng Histogram cho ảnh I1

sk = T(r) = (L − 1) ∗ X L−1

i=0 pi(r)

Bước 2: Cân bằng Histogram cho ảnh I2

tk = G(z) = (L − 1) ∗ X L−1

i=0 pi(z)

28 / 75


<!-- Page 29 -->

## Histogram Matching

Bước 3: Thực hiện xây dựng bàng ảnh xạ các mức xám mới bằng các tìm các giá trị của j theo điều kiện sau:

G(zj) − T(ri) >= 0

Bước 4: Dựa trên bảng ánh xạ tìm được ở bước 3, tiến hành cân bằng ma trận ảnh đầu vào. Chú ý: Lệnh J = imhistmatch(I, Itc ) dùng để thực hiện Histogram match ing trong Matlab. Trong đó: I là ảnh đầu vào. Itc là ảnh tham chiếu. J là ảnh đầu ra. 29 / 75

![page 29](pdfimg_Bai_2_03_Xu_ly_Histogram/image-040.png)

![page 29](pdfimg_Bai_2_03_Xu_ly_Histogram/image-041.png)

![page 29](pdfimg_Bai_2_03_Xu_ly_Histogram/image-042.png)


<!-- Page 30 -->

## Histogram Matching

Ví dụ: Cho 2 ảnh I1 và I2 được thống kê các mức xám theo bảng 1 và bảng 2. Hãy cân bằng ảnh I1 theo một biểu đồ Histogram của ảnh I2.

Bảng 1. Thống kê cho các mức xám trong ảnh I1 ri 0 1 2 3 4 5 6 7 p(ri) 0.19 0.25 0.21 0.16 0.08 0.06 0.03 0.02

Bảng 2. Thống kê cho các mức xám trong ảnh I2 zj 0 1 2 3 4 5 6 7 p(zj) 0.00 0.00 0.00 0.15 0.20 0.30 0.20 0.15

30 / 75


<!-- Page 31 -->

## Histogram Matching

Biểu đồ Histogram của ảnh I1 và ảnh I2.

31 / 75

![page 31](pdfimg_Bai_2_03_Xu_ly_Histogram/image-043.png)


<!-- Page 32 -->

## Histogram Matching

### Bước 1: Cân bằng Histogram cho ảnh thứ nhất (I1)

H1(rk ) = (L − 1) ∗ cdf (rk )

rk 0 1 2 3 4 5 6 7 p(rk ) 0.19 0.25 0.21 0.16 0.08 0.06 0.03 0.02 cdf (rk ) 0.19 0.44 0.65 0.81 0.89 0.95 0.98 1.00 H1(rk ) 1.33 3.08 4.55 5.67 6.23 6.65 6.68 7.00 R(H1(rk )) 1 3 5 6 6 7 7 7

32 / 75


<!-- Page 33 -->

## Histogram Matching

### Bước 2: Cân bằng Histogram cho ảnh thứ hai (I2)

H2(zk ) = (L − 1) ∗ cdf (zk )

zk 0 1 2 3 4 5 6 7 p(zk ) 0.00 0.00 0.00 0.15 0.20 0.30 0.20 0.15 cdf (zk ) 0.00 0.00 0.00 0.15 0.35 0.65 0.85 1.00 H2(zk ) 0.00 0.00 0.00 1.05 2.45 4.55 5.95 7.00 R(H2(zk )) 0 0 0 1 2 5 6 7

33 / 75


<!-- Page 34 -->

## Histogram Matching

Bước 3: Xây dựng bảng ánh xạ các mức xám mới dựa trên điều kiện:

(H2(zj) − H1(zi) >= 0)

Với i = 0, duyệt các giá trị của j từ 0 đến 7 để tìm j thỏa mãn điều kiện trên. Chọn được giá trị j = 3 thỏa mãn. (H2(z3) − H1(r0) = 1 − 1 >= 0)

Với i = 1, duyệt các giá trị của j từ 3 đến 7 để tìm j thỏa mãn điều kiện trên. Chọn được giá trị j = 5 thỏa mãn. (H2(z5) − H1(r1) = 5 − 3 >= 0)

. 34 / 75


<!-- Page 35 -->

# Histogram Matching

### Làm tương tự cho các giá trị i còn lại, thu được bảng ánh xạ các mức

### xám như sau:

ri H1(ri) zj H2(zj) rnew 0 1 0 0 3

1 3 1 0 5

2 5 2 0 5

3 6 3 1 6

4 6 4 2 6

5 7 5 5 7 6 7 6 6 7

7 7 7 7 7

35 / 75


<!-- Page 36 -->

## Histogram Matching

Bước 4: Bảng thống kê các mức xám của ảnh I1 sau khi sử dụng His togram matching như sau: r 3 5 6 7 p(r) 0.19 0.46 0.24 0.11

Histogram của ảnh I1 sau khi matching. 36 / 75

![page 36](pdfimg_Bai_2_03_Xu_ly_Histogram/image-044.png)


<!-- Page 37 -->

### Histogram Matching

Minh họa việc sử dụng Histogram matching

37 / 75

![page 37](pdfimg_Bai_2_03_Xu_ly_Histogram/image-045.png)


<!-- Page 38 -->

# Histogram Matching

## Ví dụ: Cho 2 ảnh I1 và I2. Hãy cân bằng Histogram Matching ảnh I1 theo

## ảnh I2.

0 1 2 3 4 7 6 5 4 3

1 2 3 4 5 6 5 4 3 2

2 3 4 5 6 5 4 3 2 1

3 4 5 6 7 4 3 2 1 0

4 5 6 7 0 3 2 1 0 7

### I1 I2

38 / 75


<!-- Page 39 -->

## Histogram Matching

Thống kê các mức xám có trong 2 ảnh I1 và I2.

Bảng 1. Thống kê cho các mức xám trong ảnh I1 ri 0 1 2 3 4 5 6 7 n(ri) 2 2 3 4 5 4 3 2 p(ri) 0.08 0.08 0.12 0.16 0.20 0.16 0.12 0.08

Bảng 2. Thống kê cho các mức xám trong ảnh I2 zj 0 1 2 3 4 5 6 7 n(zj) 2 3 4 5 4 3 2 2 p(zj) 0.80 0.12 0.16 0.20 0.16 0.12 0.08 0.08

39 / 75


<!-- Page 40 -->

## Histogram Matching

### Bước 1: Cân bằng Histogram cho ảnh thứ nhất (I1)

H1(rk ) = (L − 1) ∗ cdf (rk )

rk 0 1 2 3 4 5 6 7 p(rk ) 0.08 0.08 0.12 0.16 0.20 0.16 0.12 0.08 cdf (rk ) 0.08 0.16 0.28 0.44 0.64 0.80 0.92 1.00 H1(rk ) 0.56 1.12 1.96 3.08 4.48 5.56 6.44 7.00 R(H1(rk )) 1 1 2 3 4 6 6 7

40 / 75


<!-- Page 41 -->

## Histogram Matching

### Bước 2: Cân bằng Histogram cho ảnh thứ hai (I2)

H2(zk ) = (L − 1) ∗ cdf (zk )

zk 0 1 2 3 4 5 6 7 p(zk ) 0.80 0.12 0.16 0.20 0.16 0.12 0.08 0.08 cdf (zk ) 0.08 0.20 0.30 0.56 0.72 0.84 0.92 1.00 H2(zk ) 0.56 0.14 2.52 3.92 5.04 5.88 6.44 7.00 R(H2(zk )) 1 1 3 4 5 6 6 7

41 / 75


<!-- Page 42 -->

# Histogram Matching

### Thực hiện Histogram Matching, thu được bảng ánh xạ các mức xám như

### sau:

ri H1(ri) zj H2(zj) rnew 0 1 0 1 0

1 1 1 1 0

2 2 2 3 2

3 3 3 4 2

4 4 4 5 3

5 6 5 6 5 6 6 6 6 5

7 7 7 7 7

42 / 75


<!-- Page 43 -->

## Histogram Matching

Bước 4: Bảng thống kê các mức xám của ảnh I1 sau khi sử dụng His togram matching như sau: r 0 2 3 5 7 p(r) 0.16 0.28 0.2 0.28 0.08 Kết quả thu được: 0 1 2 3 4 0 0 2 2 3 1 2 3 4 5 0 2 2 3 5 2 3 4 5 6 2 2 3 5 5 3 4 5 6 7 2 3 5 5 7 4 5 6 7 0 3 5 5 7 0 I1 trước I1 sau 43 / 75


<!-- Page 44 -->

### Xử lý Histogram cục bộ

Các phương pháp cân bằng Histogram đã học thường không hiệu quả khi tăng cường chi tiết trên các vùng nhỏ trong ảnh.

Ảnh trước và sau cân bằng Histogram tương ứng. 44 / 75

![page 44](pdfimg_Bai_2_03_Xu_ly_Histogram/image-046.png)


<!-- Page 45 -->

### Xử lý Histogram cục bộ

Điều này có thể được giải thích là do số lượng điểm ảnh trong các vùng nhỏ sẽ không ảnh hưởng đáng kể đến sự tính toán của các biến đổi toàn bộ ảnh. Ý tưởng: Thực hiện hàm biến đổi dựa trên sự phân bố cường độ sáng

các vùng lân cận của điểm ảnh. Sử dụng 2 chỉ số là cường độ sáng trung bình và độ tương phản của ảnh làm điều kiện để cập nhật lại cường độ sáng của mỗi điểm ảnh (x,y) nằm trong 1 vùng lân cận của điểm ảnh (x,y).

45 / 75


<!-- Page 46 -->

## Xử lý Histogram cục bộ

Cho một hình ảnh I, có các mức xám ri nằm trong phạm vi \[0, L − 1\] và đặt p(ri) là xác suất xuất hiện của cường độ sáng ri trong ảnh. Bước 1: Tính cường độ sáng trung bình và chỉ số tương phản của ảnh I. Cường độ sáng trung bình của ảnh I:

m = X L−1

i=0 ri ∗ p(ri)

. Chỉ số tương phản của ảnh I (Phương sai của ảnh):

σ 2 = X L−1

i=0 (ri − m) 2 ∗ p(ri) 46 / 75

![page 46](pdfimg_Bai_2_03_Xu_ly_Histogram/image-047.png)

![page 46](pdfimg_Bai_2_03_Xu_ly_Histogram/image-048.png)


<!-- Page 47 -->

## Xử lý Histogram cục bộ

Gọi Sxy là một vùng lân cận của tọa độ (x,y) có kích thước UxV. Gọi ps(ri) là xác suất xuất hiện của mức xám ri trong vùng Sxy . Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng ảnh Sxy (x = 0, U − 1 và y = 0, V − 1). Cường độ sáng trung bình của vùng Sxy :

ms = X L−1

i=0 ri ∗ ps(ri)

Chỉ số tương phản của vùng Sxy (Phương sai của vùng Sxy ):

σ 2 s = X L−1 (ri − ms) 2 ∗ ps(ri) 47 / 75

![page 47](pdfimg_Bai_2_03_Xu_ly_Histogram/image-049.png)

![page 47](pdfimg_Bai_2_03_Xu_ly_Histogram/image-050.png)


<!-- Page 48 -->

## Xử lý Histogram cục bộ

Bước 3: Cập nhật lại cường độ sáng tại các vị trí (x,y). Điều kiện cập nhật cường độ sáng tại các điểm (x, y) như sau:

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

Khi đó cường độ sáng tại (x, y) được cập nhật theo công thức:

f (x, y) = round(C ∗ f (x, y))

Trong đó, k0, k1, k2, k3, C là các hằng số.

48 / 75


<!-- Page 49 -->

### Xử lý Histogram cục bộ

Thực hiện việc xử lý Histogram cục bộ, với vùng cục bộ lựa chọn có kích thước 3x3 và các tham số lựa chọn là: k0 = 0, k1 = 0.25, k2 = 0, k3 = 0.1, C = 50

Ảnh trước và sau xử lý Histogram cục bộ.

49 / 75

![page 49](pdfimg_Bai_2_03_Xu_ly_Histogram/image-051.png)


<!-- Page 50 -->

## Xử lý Histogram cục bộ

Ví dụ: Cho ma trận I kích thước 3x3. Hãy xử lý Histogram cục bộ với vùng cục bộ kích thước 3x3 và các tham số k0 = 0, k1 = 0.8, k2 = 0, k3 = 4, C = 1.8

4 3 0

1 0 1

4 2 3

50 / 75


<!-- Page 51 -->

## Xử lý Histogram cục bộ

Bảng thống kê các mức xám:

ri 0 1 2 3 4 ni 2 2 1 2 2 pi 2/9 2/9 1/9 2/9 2/9

Bước 1: Tính cường độ sáng trung bình và phương sai của ảnh I: Cường độ sáng trung bình của ảnh I:

m = X L−1

i=0 ri ∗ p(ri) = 0 ∗ 2 + 1 ∗ 2 + 2 ∗ 1 + 3 ∗ 2 + 4 ∗ 2 9 = 2

51 / 75

![page 51](pdfimg_Bai_2_03_Xu_ly_Histogram/image-052.png)


<!-- Page 52 -->

### Xử lý Histogram cục bộ

Chỉ số tương phản của ảnh I (Phương sai của ảnh):

σ 2 = X L−1

i=0 (ri − m) 2 ∗ p(ri)

σ 2 = (0 − 2) 2 ∗ 2 9 + (1 − 2) 2 ∗ 2 9 + (2 − 2) 2 ∗ 1 9 + (3 − 2) 2 ∗ 2 9 + (4 − 2) 2 ∗

= 8 9 + 2 9 + 0 9 + 2 9 + 8 9

= 20 9 = 2.2222

52 / 75

![page 52](pdfimg_Bai_2_03_Xu_ly_Histogram/image-053.png)


<!-- Page 53 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (0,0). Vùng cục bộ S(0, 0) kích thước 3x3 thu được như sau: 0 0 0 0 4 3 0 1 0

Bảng thống kê tần số suất hiện các mức xám trong vùng S(0, 0)

ri 0 1 3 4 ni 6 1 1 1 pi 6/9 1/9 1/9 1/9 53 / 75


<!-- Page 54 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(0, 0):

ms(0, 0) = 0 ∗ 6 + 1 ∗ 1 + 3 ∗ 1 + 4 ∗ 1 9 = 8 9 = 0.8889.

Chỉ số tương phản của vùng S(0, 0):

σ 2 s (0, 0) = (0 − 8 9 ) 2 ∗ 6 9 + (1 − 8 9 ) 2 ∗ 1 9 + (3 − 8 9 ) 2 ∗ 1 9 + (4 − 8 9 ) 2 ∗ 1 9

= 170 81 = 2.0988

54 / 75

![page 54](pdfimg_Bai_2_03_Xu_ly_Histogram/image-054.png)

![page 54](pdfimg_Bai_2_03_Xu_ly_Histogram/image-055.png)


<!-- Page 55 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(0, 0).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 8 9 <= 0.8 ∗ 2

0 ∗ 20 9 <= 170 81 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (0,0):

f (0, 0) = round(C ∗ f (x, y)) = round(1.8 ∗ 4) = 7 55 / 75


<!-- Page 56 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(0, 0):

ms(0, 0) = 0 ∗ 6 + 1 ∗ 1 + 3 ∗ 1 + 4 ∗ 1 9 = 8 9 = 0.8889.

Chỉ số tương phản của vùng S(0, 0):

σ 2 s (0, 0) = (0 − 8 9 ) 2 ∗ 6 9 + (1 − 8 9 ) 2 ∗ 1 9 + (3 − 8 9 ) 2 ∗ 1 9 + (4 − 8 9 ) 2 ∗ 1 9

= 170 81 = 2.0988

56 / 75

![page 56](pdfimg_Bai_2_03_Xu_ly_Histogram/image-056.png)

![page 56](pdfimg_Bai_2_03_Xu_ly_Histogram/image-057.png)


<!-- Page 57 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (0,1). Vùng cục bộ S(0, 1) kích thước 3x3 thu được như sau: 0 0 0 4 3 0 1 0 1

Bảng thống kê tần số suất hiện các mức xám trong vùng S(0, 1)

ri 0 1 3 4 ni 5 2 1 1 pi 5/9 2/9 1/9 1/9 57 / 75


<!-- Page 58 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(0, 1):

ms(0, 1) = 0 ∗ 5 + 1 ∗ 2 + 3 ∗ 1 + 4 ∗ 1 9 = 9 9 = 1.

Chỉ số tương phản của vùng S(0, 1):

σ 2 s (0, 1) = (0 − 1) 2 ∗ 5 9 + (1 − 1) 2 ∗ 2 9 + (3 − 1) 2 ∗ 1 9 + (4 − 1) 2 ∗ 1 9 = 2

58 / 75

![page 58](pdfimg_Bai_2_03_Xu_ly_Histogram/image-058.png)

![page 58](pdfimg_Bai_2_03_Xu_ly_Histogram/image-059.png)


<!-- Page 59 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(0, 1).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 1 <= 0.8 ∗ 2

0 ∗ 20 9 <= 2 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (0,1):

f (0, 1) = round(C ∗ f (x, y)) = round(1.8 ∗ 3) = 5 59 / 75


<!-- Page 60 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (1,0). Vùng cục bộ S(1, 0) kích thước 3x3 thu được như sau: 0 4 3 0 1 0 0 4 2

Bảng thống kê tần số suất hiện các mức xám trong vùng S(1, 0)

ri 0 1 2 3 4 ni 4 1 1 1 2 pi 4/9 1/9 1/9 1/9 2/9 60 / 75


<!-- Page 61 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(1, 0):

ms(1, 0) = 0 ∗ 4 + 1 ∗ 1 + 2 ∗ 1 + 3 ∗ 1 + 4 ∗ 2 9 = 14 9 = 1.5556.

Chỉ số tương phản của vùng S(1, 0):

σ 2 s (1, 0) = (0 − 14 9 ) 2 ∗ 4 9 + (1 − 14 9 ) 2 ∗ 1 9 + (2 − 14 9 ) 2 ∗ 1 9

+ (3 − 14 9 ) 2 ∗ 1 9 + (4 − 14 9 ) 2 ∗ 2 9

= 218 81 = 2.6914

61 / 75

![page 61](pdfimg_Bai_2_03_Xu_ly_Histogram/image-060.png)

![page 61](pdfimg_Bai_2_03_Xu_ly_Histogram/image-061.png)


<!-- Page 62 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(1, 0).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 14 9 <= 0.8 ∗ 2

0 ∗ 20 9 <= 218 81 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (1,0):

f (1, 0) = round(C ∗ f (x, y)) = round(1.8 ∗ 1) = 2 62 / 75


<!-- Page 63 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (1,2). Vùng cục bộ S(1, 2) kích thước 3x3 thu được như sau: 3 0 0 0 1 0 2 3 0

Bảng thống kê tần số suất hiện các mức xám trong vùng S(1, 2)

ri 0 1 2 3 ni 5 1 1 2 pi 5/9 1/9 1/9 2/9 63 / 75


<!-- Page 64 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(1, 2):

ms(1, 2) = 0 ∗ 5 + 1 ∗ 1 + 2 ∗ 1 + 3 ∗ 2 9 = 1.

Chỉ số tương phản của vùng S(1, 2):

σ 2 s (1, 2) = (0 − 1) 2 ∗ 5 9 + (1 − 1) 2 ∗ 1 9 + (2 − 1) 2 ∗ 1 9 + (3 − 1) 2 ∗ 2 9

= 14 9 = 1.5556

64 / 75

![page 64](pdfimg_Bai_2_03_Xu_ly_Histogram/image-062.png)

![page 64](pdfimg_Bai_2_03_Xu_ly_Histogram/image-063.png)


<!-- Page 65 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(1, 2).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 1 <= 0.8 ∗ 2

0 ∗ 20 9 <= 14 9 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (1,2):

f (1, 2) = round(C ∗ f (x, y)) = round(1.8 ∗ 1) = 2 65 / 75


<!-- Page 66 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (2,0). Vùng cục bộ S(2, 0) kích thước 3x3 thu được như sau: 0 1 0 0 4 2 0 0 0

Bảng thống kê tần số suất hiện các mức xám trong vùng S(2, 0)

ri 0 1 2 4 ni 6 1 1 1 pi 6/9 1/9 1/9 1/9 66 / 75


<!-- Page 67 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(2, 0):

ms(2, 0) = 0 ∗ 6 + 1 ∗ 1 + 2 ∗ 1 + 4 ∗ 1 9 = 7 9 = 0.7778.

Chỉ số tương phản của vùng S(2, 0):

σ 2 s (2, 0) = (0 − 7 9 ) 2 ∗ 6 9 + (1 − 7 9 ) 2 ∗ 1 9 + (2 − 7 9 ) 2 ∗ 1 9 + (4 − 7 9 ) 2 ∗ 1 9

= 140 81 = 1.7284

67 / 75

![page 67](pdfimg_Bai_2_03_Xu_ly_Histogram/image-064.png)

![page 67](pdfimg_Bai_2_03_Xu_ly_Histogram/image-065.png)


<!-- Page 68 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(2, 0).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 7 9 <= 0.8 ∗ 2

0 ∗ 20 9 <= 140 81 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (2,0):

f (2, 0) = round(C ∗ f (x, y)) = round(1.8 ∗ 4) = 7 68 / 75


<!-- Page 69 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (2,1). Vùng cục bộ S(2, 1) kích thước 3x3 thu được như sau: 1 0 1 4 2 3 0 0 0

Bảng thống kê tần số suất hiện các mức xám trong vùng S(2, 1)

ri 0 1 2 3 4 ni 4 2 1 1 1 pi 4/9 2/9 1/9 1/9 1/9 69 / 75


<!-- Page 70 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(2, 1):

ms(2, 1) = 0 ∗ 4 + 1 ∗ 2 + 2 ∗ 1 + 3 ∗ 1 + 4 ∗ 1 9 = 11 9 = 1.2222.

Chỉ số tương phản của vùng S(2, 1):

σ 2 s (2, 1) = (0 − 11 9 ) 2 ∗ 4 9 + (1 − 11 9 ) 2 ∗ 2 9 + (2 − 11 9 ) 2 ∗ 1 9

+ (3 − 11 9 ) 2 ∗ 1 9 + (4 − 11 9 ) 2 ∗ 1 9

= 158 81 = 1.9506

70 / 75

![page 70](pdfimg_Bai_2_03_Xu_ly_Histogram/image-066.png)

![page 70](pdfimg_Bai_2_03_Xu_ly_Histogram/image-067.png)


<!-- Page 71 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(2, 1).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 11 9 <= 0.8 ∗ 2

0 ∗ 20 9 <= 158 81 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (2,1):

f (2, 1) = round(C ∗ f (x, y)) = round(1.8 ∗ 2) = 4 71 / 75


<!-- Page 72 -->

## Xử lý Histogram cục bộ

Bước 2: Tính cường độ sáng trung bình và chỉ số tương phản của tất cả các vùng S(x, y). Đặt cửa sổ kích thước 3x3 tại vị trí (x,y) = (2,2). Vùng cục bộ S(2, 2) kích thước 3x3 thu được như sau: 0 1 0 2 3 0 0 0 0

Bảng thống kê tần số suất hiện các mức xám trong vùng S(2, 2)

ri 0 1 2 3 ni 6 1 1 1 pi 6/9 1/9 1/9 1/9 72 / 75


<!-- Page 73 -->

## Xử lý Histogram cục bộ

Cường độ sáng trung bình của vùng S(2, 2):

ms(2, 2) = 0 ∗ 6 + 1 ∗ 1 + 2 ∗ 1 + 3 ∗ 1 9 = 6 9 = 0.6667.

Chỉ số tương phản của vùng S(2, 2):

σ 2 s (2, 2) = (0 − 6 9 ) 2 ∗ 6 9 + (1 − 6 9 ) 2 ∗ 1 9 + (2 − 6 9 ) 2 ∗ 1 9 + (3 − 6 9 ) 2 ∗ 1 9

= 10 9 = 1.1111

73 / 75

![page 73](pdfimg_Bai_2_03_Xu_ly_Histogram/image-068.png)

![page 73](pdfimg_Bai_2_03_Xu_ly_Histogram/image-069.png)


<!-- Page 74 -->

## Xử lý Histogram cục bộ

Bước 3: Kiểm tra điều kiện để cập nhật cường độ sáng tại S(2, 2).

k0m <= ms <= k1m k2σ 2 <= σ 2 s <= k3σ 2

 

 0 ∗ 2 <= 6 9 <= 0.8 ∗ 2

0 ∗ 20 9 <= 10 9 <= 4 ∗ 20 9 Nhận thấy điều kiện thỏa mãn, khi đó cập nhật lại cường độ sáng tại vị trí (2,2):

f (2, 2) = round(C ∗ f (x, y)) = round(1.8 ∗ 3) = 5 74 / 75


<!-- Page 75 -->

### Xử lý Histogram cục bộ

Thu được ma trận sau khi xử lý Histogram cục bộ như sau:

7 5 0

2 0 2

7 4 5

75 / 75

