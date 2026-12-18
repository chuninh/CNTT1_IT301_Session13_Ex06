
# Phân tích lỗi: làm sạch mã khuyến mãi

## 1. Chạy tay kịch bản (mã hiện tại)

| Mã đầu vào   | Sau chuẩn hóa hiện tại | Kết quả mã hiện tại |
|--------------|------------------------|---------------------|
| XANH50       | XANH50                 | XANH50 |
| xanhtet      | xanhtet                | xanhtet |
| GIAM20       | GIAM20                 | GIAM20 |
| Rỗng         | ""                     | "" |
| XANH50       | XANH50                 | Bị trùng |
| Giam20       | Giam20                 | Giam20 |
| SANBAY       | SANBAY                 | SANBAY |
| Khoảng trắng | ""                     | Bị trùng |

Mã hiện tại không đổi chữ thường thành chữ hoa, không loại mã rỗng và không giữ thứ tự vì dùng set.

## 2. Thứ tự của set giữa các lần chạy

Chạy chương trình 3 lần có thể cho thứ tự khác nhau.

Nguyên nhân là set không giữ thứ tự thêm vào. Python sử dụng hash() để xác định vị trí lưu phần tử. Hash của chuỗi mặc định có thể thay đổi giữa các lần chạy chương trình do cơ chế hash randomization.

Vì vậy list(set(...)) không đảm bảo thứ tự ban đầu.

## 3. Thiết kế set đã gặp + list kết quả (chạy tay)

Dùng một set `seen` để kiểm tra trùng và một list `result` để giữ thứ tự.

| Mã đầu vào   | Sau chuẩn hóa | seen                    | result |
|--------------|---------------|-------------------------|--------|
| XANH50       | XANH50        | XANH50                  | XANH50 |
| xanhtet      | XANHTET       | XANH50, XANHTET         | XANH50, XANHTET |
| GIAM20       | GIAM20        | XANH50, XANHTET, GIAM20 | XANH50, XANHTET, GIAM20 |
| Rỗng         | ""            | Không đổi               | Không đổi |
| XANH50       | XANH50        | Không đổi               | Không đổi |
| Giam20       | GIAM20        | Không đổi               | Không đổi |
| SANBAY       | SANBAY        | Thêm SANBAY             | Thêm SANBAY |
| Khoảng trắng | ""            | Không đổi               | Không đổi |

Kết quả: XANH50, XANHTET, GIAM20, SANBAY.

## 4. Chi phí của new_codes

Mã cũ dùng `code not in old` với old là list.

Nếu old có m phần tử, mỗi lần tìm kiếm có thể duyệt m phần tử, độ phức tạp O(m).

Với n mã mới, tổng độ phức tạp là O(n*m).

Sau khi sửa, chuyển old thành set. Kiểm tra mỗi mã trung bình O(1).

Tổng thời gian mới là O(n + m) trung bình.

## 5. Số đo khi kích thước gấp đôi

Đo thời gian với m = n = 5.000, 10.000, 20.000.

| Kích thước mỗi danh sách | Trước khi sửa | Sau khi sửa |
|--------------------------|---------------|-------------|
| 5.000                    | 0.294487 giây | 0.003285    |
| 10.000                   | 1.076132 giây | 0.004       |
| 20.000                   | 5.332425 giây | 0.012436    |

Trước khi sửa, khi kích thước gấp đôi, thời gian có thể tăng khoảng 4 lần do O(n*m).

Sau khi sửa, thời gian tăng khoảng 2 lần do O(n+m).

Kết quả thực tế còn phụ thuộc máy tính và dữ liệu.

## 6. Vì sao không sắp xếp

Không thể dùng sorted() để giữ thứ tự ban đầu vì sorted() sắp xếp theo bảng chữ cái.

Thứ tự hiển thị sẽ thay đổi so với thứ tự các phòng ban gửi lên. Vì vậy phải dùng list để lưu thứ tự xuất hiện đầu tiên.

## 7. Bộ nhớ phụ

- clean_codes: O(k), với k là số mã đầu vào. Set và list cùng lưu các mã không trùng.
- new_codes: O(m+n), với m là số mã cũ và n là số mã mới. Cần set mã cũ, danh sách mã mới đã làm sạch và danh sách kết quả.

## 8. Bộ dữ liệu thử

| Dữ liệu                                                                                | Kết quả mong đợi | Sau khi sửa |
|----------------------------------------------------------------------------------------|------------------|------|
| Đợt rỗng: []                                                                           | []               | Đúng |
| Chỉ có mã rỗng: ["", "  "]                                                             | []               | Đúng |
| Một mã viết ba kiểu: ["abc", " ABC ", "Abc"]                                           | ["ABC"]          | Đúng |
| Mã mới trùng mã cũ khác hoa thường: existing=["GIAM20"], incoming=["giam20", "DEMMUA"] | ["DEMMUA"]       | Đúng |
| Không có mã mới: existing=["A", "B"], incoming=["a", "b"]                              | []               | Đúng |
