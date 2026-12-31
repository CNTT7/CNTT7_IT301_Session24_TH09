# Phân tích và thiết kế: xếp hạng tài xế Lalamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem | Chọn 1 | Hàng xếp theo hạng tăng dần, cùng hạng theo mã | Rỗng -> `Có 0 tài xế` |
| 2. Thêm | Mã và số chuyến | `Đã thêm <mã>: <c> chuyến` | Mã sai/trùng, chuyến ngoài phạm vi -> lỗi; không thêm |
| 3. Đối chiếu | Hạt giống, số bộ | Khớp hoặc báo lệch/bộ lệch đầu | Sai hạt giống/số bộ -> lỗi |
| 4. Đo | Chọn 4 | Bảng n 500/1000/2000, ms hai bản |  |
| 5. Thoát | Chọn 5 | `Tạm biệt!` |  |

## 2. Luồng chương trình

Lặp menu; với mỗi chọn gọi hàm tương ứng; các lỗi dữ liệu bắt `ValueError` và in `Lỗi: ...`; chỉ chọn 5 thoát.

## 3. Số phép so sánh của bản cũ

Với n tài xế, bản cũ duyệt `n` tài xế ngoài và `n` tài xế trong -> n² phép so sánh (mỗi tài xế n lần).

## 4. Thiết kế bản mới và Big-O

Đếm tần suất từng mức chuyến bằng dict, sắp các mức giảm dần, cộng số tài xế ở mức cao hơn để suy ra hạng, sau đó gán hạng theo thứ tự đầu vào. Không sửa `counts`, không dùng vòng lặp lồng nhau. Time O(n + u log u), trong đó u là số mức khác nhau; với miền giá trị nhỏ thực tế gần O(n). Memory O(n+u).

## 5. Bằng chứng cùng kết quả

| Hạt giống | Số bộ | Kết quả |
|---|---|---|
| 7 | 300 | Khớp cả 300 |
| 24 | 200 | Khớp cả 200 |
| 31 | 500 | Khớp cả 500 |

## 6. Số đo bản cũ và bản mới

Python 3.12.10; máy đo tự chạy:

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 5.163 | 0.112 |
| 1000 | 23.191 | 0.251 |
| 2000 | 92.594 | 0.331 |

Khi n gấp đôi, bản cũ tăng gần 4 lần; bản mới tăng khoảng 2 lần trở xuống. Chọn bản mới vì thời gian và khả năng mở rộng.

## 7. Nghiên cứu mở rộng: cProfile (nguồn đã đọc)

Tệp `nghien_cuu.py` chạy cả hai bản với 3.000 tài xế dưới `cProfile`, so sánh số lần gọi và thời gian tích lũy của các hàm.

`cProfile` trả lời hàm nào được gọi nhiều, tổng thời gian tại hàm và thời gian tích lũy; `timeit` chỉ đo tổng thời gian thực thi một đoạn. Tài liệu: Python docs, https://docs.python.org/3/library/profile.html
