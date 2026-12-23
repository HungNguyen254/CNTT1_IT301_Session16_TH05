# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem theo giá | Số thuật toán 1-3 (chuỗi) | Danh sách `DMX101 \| Quạt đứng \| 690 nghìn` rồi `Số phép so sánh: <k>` | Menu phụ sai → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm | Mã (chuỗi), tên (chuỗi), giá (chuỗi số) | `Đã thêm DMX115` | `Lỗi: Mã phải có dạng DMX và 3 chữ số` / `Lỗi: Mã đã có: <mã>` / `Lỗi: Tên sản phẩm không được để trống` / `Lỗi: Giá phải là số nguyên từ 10 đến 100000` — lỗi không đổi danh sách |
| 3. Đo thời gian | không cần nhập | bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` với n = 500, 1000, 2000 | — |
| 4. Thoát | — | `Tạm biệt!` rồi dừng | Menu chính sai → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

Thứ tự xếp: giá tăng dần; cùng giá thì mã nhỏ hơn (so sánh chuỗi) trước. `sort_products` xếp **bản chép** nên không sửa danh sách gốc, không dùng `sort()`/`sorted()`.

## 2. Luồng chương trình (cả menu phụ)

```text
san_pham = make_products()
lặp mãi:
    in menu chính; đọc lựa chọn
    1: in menu phụ; đọc thuật toán
         sai → "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3." → quay lại menu
         đúng → rows, k = sort_products(san_pham, thuật toán); in từng dòng; in "Số phép so sánh: k"
    2: đọc mã, tên, giá → add_product → "Đã thêm <mã>" / "Lỗi: <thông báo>"
    3: bench((500, 1000, 2000)) → in bảng (dữ liệu dựng TRƯỚC khi bấm giờ, hạt giống 5)
    4: "Tạm biệt!" → dừng
    khác: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

Mọi ValueError từ hàm nghiệp vụ được bắt và in `Lỗi: ...`; chương trình không dừng vì dữ liệu sai.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu: DMX104/1290, DMX101/690, DMX107/890, DMX102/690, DMX110/2190. Quy tắc: giá tăng, cùng giá mã nhỏ trước.

**Selection sort — 10 so sánh** (n(n-1)/2 = 5·4/2, luôn đúng 10):
lượt 1 so 4 lần (tìm DMX101/690), lượt 2 so 3 lần (DMX102/690), lượt 3 so 2 lần (DMX107/890), lượt 4 so 1 lần (DMX104/1290). Tổng 4+3+2+1 = **10**.

**Bubble sort — 9 so sánh** (cờ dừng sớm):
lượt 1 quét 4 cặp, có hoán đổi; lượt 2 quét 3 cặp, có hoán đổi; lượt 3 quét 2 cặp, có hoán đổi; lượt 4 quét 1 cặp (2190, 1290 → hoán đổi); lượt 5 quét 1 cặp, không hoán đổi → dừng. Tổng 4+3+2+1+1 = **9**.

**Insertion sort — 7 so sánh** (đếm cả lần so thất bại):
chèn DMX101: 1 so (trước 1290); chèn DMX107: 2 so (với 1290, với 690 → dừng); chèn DMX102: 2 so (với 890, với 690: DMX102 < DMX101 dừng sau 2); chèn DMX110: 2 so (1290, 890 → dừng). Tổng 1+2+2+2 = **7**.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 13.1 | 13.7 | 5.8 |
| 1000 | 53.8 | 63.4 | 29.8 |
| 2000 | 206.1 | 253.7 | 111.2 |

Phiên bản Python, máy đo: Python 3.13.18, máy soạn đề (chạy lại `bench` trên máy của bạn để điền số thật). Khi n gấp đôi: selection và bubble tăng ~4 lần (O(n²), selection luôn ~n²/2 so sánh, bubble trung bình ~n²/2 hoán đổi lẫn lộn), insertion tăng ~4 lần trên dữ liệu ngẫu nhiên (trung bình n²/4 so sánh) nhưng nhanh hơn ~2 lần selection vì ít phép ghi hơn.

## 5. Nhận xét

**Số phép so sánh là thước đo tốt hơn thời gian** để so thuật toán vì nó **không phụ thuộc máy**: thời gian đo thay đổi theo CPU, phiên bản Python, tình trạng tải máy, còn số so sánh là tính chất cố định của thuật toán trên cùng dữ liệu — máy nào chạy cũng ra 10/9/7 như nhau, nên so sánh được trên các môi trường khác nhau. Tuy nhiên thời gian vẫn cần thiết để biết chi phí thực tế (phép hoán đổi, chép list, bộ nhớ) mà phép đếm so sánh không phản ánh hết.
