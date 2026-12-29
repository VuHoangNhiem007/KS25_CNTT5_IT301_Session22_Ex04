
# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

Dữ liệu được lưu theo cấu trúc:

- Danh sách bưu cục: `offices`
- Mỗi bưu cục gồm tên và danh sách bưu phẩm.
- Mỗi bưu phẩm là tuple `(giờ nhận, mã bưu phẩm)`.
- Danh sách bưu phẩm trong mỗi bưu cục luôn được xếp tăng dần theo giờ.

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi / bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không cần nhập | In số thứ tự, tên bưu cục và số bưu phẩm | Không có |
| 2. Nhận bưu phẩm | Số bưu cục, mã bưu phẩm, giờ nhận | Thêm bưu phẩm vào cuối danh sách bưu cục và thông báo nhận thành công | Sai số bưu cục, mã sai, mã trùng, giờ sai hoặc giờ sớm hơn bưu phẩm cuối |
| 3. Xem bảng kê chung | Không cần nhập | Trộn danh sách các bưu cục, in bảng kê và số phép so sánh | Danh sách rỗng vẫn trả bảng kê rỗng |
| 4. Xem trong khung giờ | Giờ bắt đầu, giờ kết thúc | In các bưu phẩm trong khoảng thời gian, tính cả hai đầu | Giờ sai, giờ bắt đầu muộn hơn giờ kết thúc hoặc không có bưu phẩm |
| 5. Thoát | Lựa chọn 5 | In `Tạm biệt!` và kết thúc chương trình | Không có |

### Thông báo lỗi

- `Bưu cục phải từ 1 đến 3`
- `Mã bưu phẩm phải có dạng VP và 4 chữ số`
- `Mã bưu phẩm đã có: <mã>`
- `Giờ phải có dạng HH:MM từ 06:00 đến 21:00`
- `Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)`
- `Giờ bắt đầu không được muộn hơn giờ kết thúc`

Tất cả lỗi dữ liệu được bắt bằng `try/except ValueError` và in sau tiền tố `Lỗi:`. Chương trình không dừng khi người dùng nhập sai.

## 2. Luồng chương trình

### Chức năng 1: Xem các bưu cục

1. Duyệt danh sách `offices`.
2. Lấy tên và số lượng bưu phẩm.
3. In thông tin từng bưu cục.

### Chức năng 2: Nhận bưu phẩm

Kiểm tra theo đúng thứ tự:

1. Kiểm tra số thứ tự bưu cục từ 1 đến 3.
2. Chuẩn hóa mã thành chữ hoa.
3. Kiểm tra mã có dạng VP và 4 chữ số.
4. Kiểm tra mã không trùng ở bất kỳ bưu cục nào.
5. Kiểm tra định dạng giờ nhận.
6. Kiểm tra giờ mới không sớm hơn giờ cuối của bưu cục.
7. Nếu hợp lệ, thêm bưu phẩm vào cuối danh sách.

Nếu có lỗi, không thay đổi dữ liệu.

### Chức năng 3: Xem bảng kê chung

1. Khởi tạo danh sách kết quả rỗng.
2. Lần lượt lấy danh sách bưu phẩm của từng bưu cục.
3. Gọi `merge_two()` để trộn danh sách hiện tại với danh sách tiếp theo.
4. Cộng số phép so sánh.
5. Trả về bảng kê chung và tổng phép so sánh.

### Chức năng 4: Xem bưu phẩm trong khung giờ

1. Kiểm tra giờ bắt đầu.
2. Kiểm tra giờ kết thúc.
3. Kiểm tra giờ bắt đầu không muộn hơn giờ kết thúc.
4. Tạo bảng kê chung bằng `merge_all()`.
5. Dùng `bisect_left()` và `bisect_right()` để tìm hai vị trí.
6. Dùng lát cắt để lấy các bưu phẩm trong khoảng.

### Mã giả tổng quát

```text
offices = make_offices()

WHILE chương trình chưa thoát:
    HIỂN THỊ menu
    NHẬN lựa chọn

    IF lựa chọn == 1:
        HIỂN THỊ các bưu cục

    ELIF lựa chọn == 2:
        NHẬP bưu cục, mã, giờ
        GỌI add_parcel()
        NẾU lỗi: IN thông báo lỗi

    ELIF lựa chọn == 3:
        rows, count = merge_all(offices)
        HIỂN THỊ rows
        HIỂN THỊ tổng số bưu phẩm và phép so sánh

    ELIF lựa chọn == 4:
        NHẬP giờ bắt đầu và kết thúc
        GỌI in_window()
        HIỂN THỊ kết quả

    ELIF lựa chọn == 5:
        IN "Tạm biệt!"
        KẾT THÚC

    ELSE:
        IN thông báo lựa chọn không hợp lệ
```

## 3. Trộn lần lượt: giải thuật và chạy tay

### Giải thuật merge_two()

Hai danh sách đầu vào đều đã được sắp xếp theo giờ nhận.

Sử dụng hai con trỏ:

- `i`: vị trí hiện tại của danh sách trái.
- `j`: vị trí hiện tại của danh sách phải.

Các bước:

1. Tạo danh sách kết quả rỗng.
2. So sánh giờ của hai phần tử hiện tại.
3. Nếu giờ bên trái nhỏ hơn hoặc bằng bên phải, lấy phần tử bên trái.
4. Nếu giờ bên phải nhỏ hơn, lấy phần tử bên phải.
5. Mỗi lần so sánh tăng biến đếm lên 1.
6. Khi một danh sách hết phần tử, nối phần còn lại của danh sách kia.
7. Trả về danh sách mới và số phép so sánh.

### Ví dụ chạy tay

Trộn:

```python
left = [
    ("07:10", "VP1001"),
    ("08:40", "VP1004"),
    ("10:05", "VP1007")
]

right = [
    ("07:10", "VP1002"),
    ("09:00", "VP1005")
]
```

| Lần | Giờ bên trái | Giờ bên phải | Chọn |
|---:|---|---|---|
| 1 | 07:10 | 07:10 | Bên trái |
| 2 | 08:40 | 07:10 | Bên phải |
| 3 | 08:40 | 09:00 | Bên trái |
| 4 | 10:05 | 09:00 | Bên phải |

Danh sách kết quả:

```text
07:10 - VP1001
07:10 - VP1002
08:40 - VP1004
09:00 - VP1005
10:05 - VP1007
```

Số phép so sánh: 4.

### Giải thuật merge_all()

1. Khởi tạo `result = []`.
2. Khởi tạo `total_comparisons = 0`.
3. Duyệt lần lượt từng bưu cục.
4. Gọi `merge_two(result, parcels)`.
5. Cập nhật kết quả và cộng số phép so sánh.
6. Trả về kết quả và tổng số phép so sánh.

## 4. Quy định cùng giờ

Khi hai bưu phẩm có cùng giờ nhận, bưu phẩm thuộc danh sách bên trái được lấy trước.

Sử dụng điều kiện:

```python
if left[i][0] <= right[j][0]:
```

Không sử dụng `<` vì nếu chỉ dùng `<`, bưu phẩm bên phải sẽ được lấy trước khi hai giờ bằng nhau.

Trong `merge_all()`, các bưu cục được trộn theo thứ tự ban đầu. Vì vậy, khi cùng giờ, bưu cục đứng trước sẽ được ưu tiên.

Ví dụ:

```text
Cầu Giấy: 07:10 - VP1001
Hà Đông:  07:10 - VP1002
```

Kết quả:

```text
07:10 - VP1001
07:10 - VP1002
```

Dữ liệu ban đầu không bị thay đổi.

## 5. Chi phí khi có k bưu cục

Gọi:

- `k`: số lượng bưu cục.
- `n`: tổng số bưu phẩm.
- `n_i`: số bưu phẩm của bưu cục thứ i.

### merge_two()

Với hai danh sách có tổng cộng n phần tử:

- Thời gian: O(n).
- Bộ nhớ phụ: O(n), do tạo danh sách kết quả mới.

### merge_all()

Trộn lần lượt từng bưu cục:

- Mỗi bưu phẩm được đưa vào danh sách kết quả.
- Mỗi lần trộn có thể phải duyệt qua các phần tử hiện tại và danh sách tiếp theo.
- Thời gian tổng quát: O(k × n).
- Bộ nhớ phụ: O(n) cho danh sách kết quả.

Đây là cách trộn lần lượt theo đúng yêu cầu bài tập, không sử dụng `sort()` hoặc `sorted()`.

### in_window()

- `merge_all()`: O(k × n).
- `bisect_left()`: O(log n).
- `bisect_right()`: O(log n).
- Lát cắt kết quả có k phần tử: O(k).

Tổng thời gian: O(k × n + log n + k).

### add_parcel()

- Kiểm tra mã trùng: O(n).
- Kiểm tra giờ cuối: O(1).
- Thêm cuối danh sách: O(1) trung bình.

Tổng thời gian: O(n) do phải kiểm tra mã trùng trên toàn bộ bưu cục.
