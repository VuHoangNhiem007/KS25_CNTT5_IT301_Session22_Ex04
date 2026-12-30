
# Phân tích và thiết kế: cước taxi Vinasun

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem bảng cước | Loại xe đang chọn | Bảng gồm 4 bậc và đơn giá tương ứng | Không có dữ liệu nhập |
| 2. Chọn loại xe | Chuỗi "4" hoặc "7" | Đang tính cho xe 4 chỗ hoặc 7 chỗ | Lỗi: Loại xe phải là 4 hoặc 7 |
| 3. Tính một chuyến | Quãng đường dạng chuỗi | Quãng đường, bậc và cước | Lỗi: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân |
| 4. Tính nhiều chuyến | Chuỗi các quãng đường, phân cách bằng dấu ; | Kết quả từng chuyến và tổng cước | Chuyến thứ k: <lỗi>; hoặc Chưa nhập chuyến nào |
| 5. Thoát | Lựa chọn 5 | Tạm biệt! | Không có |

### Các trường hợp kiểm tra dữ liệu

| Dữ liệu | Kết quả |
|---|---|
| 12.5 | Hợp lệ, chuyển thành 125 |
| 10 | Hợp lệ, chuyển thành 100 |
| 0.1 | Hợp lệ, chuyển thành 1 |
| 999.9 | Hợp lệ, chuyển thành 9999 |
| 0 hoặc 0.0 | Không hợp lệ |
| 1000 | Không hợp lệ |
| 12.55 | Không hợp lệ |
| 1,5 | Không hợp lệ |
| 5. | Không hợp lệ |
| Chữ hoặc chuỗi rỗng | Không hợp lệ |
| Loại xe 5 | Không hợp lệ |
| Danh sách " ; " | Chưa nhập chuyến nào |
| Danh sách "3; 0; 5" | Lỗi: Chuyến thứ 2: Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân |

## 2. Luồng chương trình và menu phụ

### Luồng chương trình

1. Khởi động chương trình với loại xe mặc định là xe 4 chỗ.
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Xử lý theo lựa chọn:
   - Chọn 1: Hiển thị bảng cước của xe đang chọn.
   - Chọn 2: Hiển thị menu phụ, nhận loại xe 4 hoặc 7 và cập nhật loại xe.
   - Chọn 3: Nhận quãng đường, kiểm tra dữ liệu, xác định bậc và tính cước.
   - Chọn 4: Nhận danh sách chuyến, kiểm tra toàn bộ dữ liệu, tính cước từng chuyến và tổng cước.
   - Chọn 5: In lời chào tạm biệt và kết thúc chương trình.
   - Lựa chọn khác: In thông báo lựa chọn không hợp lệ.
5. Quay lại menu chính sau mỗi thao tác, trừ khi người dùng chọn thoát.

### Mã giả

```text
car = "4"

Lặp vô hạn:
    Hiển thị menu chính
    Nhập lựa chọn

    Nếu lựa chọn == 1:
        Hiển thị bảng cước

    Nếu lựa chọn == 2:
        Nhập loại xe
        Kiểm tra loại xe
        Nếu hợp lệ:
            Cập nhật loại xe
        Nếu không:
            In lỗi

    Nếu lựa chọn == 3:
        Nhập quãng đường
        Kiểm tra quãng đường
        Xác định bậc
        Tính cước
        In kết quả

    Nếu lựa chọn == 4:
        Nhập danh sách chuyến
        Kiểm tra và tính toàn bộ chuyến
        Nếu hợp lệ:
            In từng chuyến
            In tổng cước
        Nếu không hợp lệ:
            In lỗi, không in kết quả chuyến

    Nếu lựa chọn == 5:
        In "Tạm biệt!"
        Kết thúc vòng lặp

    Nếu lựa chọn không hợp lệ:
        In thông báo lỗi
```

## 3. bisect_left hay bisect_right: bảng bậc

### Chọn bisect_left

Sử dụng:

```python
from bisect import bisect_left

LIMITS = [10, 100, 300]

def tier_of(tenths):
    return bisect_left(LIMITS, tenths)
```

Quãng đường được lưu theo đơn vị 0,1 km:

- 10 tương ứng 1 km.
- 100 tương ứng 10 km.
- 300 tương ứng 30 km.

Vì ngưỡng thuộc bậc dưới nên phải dùng bisect_left.

### Bảng so sánh

| Quãng đường | Giá trị tenths | bisect_left | Bậc đúng | bisect_right | Bậc theo right |
|---|---:|---:|---:|---:|---:|
| 1 km | 10 | 0 | 1 | 1 | 2 |
| 1.1 km | 11 | 1 | 2 | 1 | 2 |
| 10 km | 100 | 1 | 2 | 2 | 3 |
| 10.1 km | 101 | 2 | 3 | 2 | 3 |
| 30 km | 300 | 2 | 3 | 3 | 4 |
| 30.1 km | 301 | 3 | 4 | 3 | 4 |

Kết luận:

- bisect_left trả về vị trí đầu tiên có giá trị lớn hơn hoặc bằng quãng đường.
- bisect_right trả về vị trí đầu tiên có giá trị lớn hơn quãng đường.
- Đề bài yêu cầu ngưỡng thuộc bậc dưới, vì vậy bisect_left là lựa chọn đúng.

## 4. Cước lũy tiến: giải thuật, chạy tay 12.5 km

### Công thức

Cước mỗi bậc:

```text
Cước bậc = Quãng đường thuộc bậc × Đơn giá / 10
```

Chia 10 vì quãng đường được lưu theo đơn vị 0,1 km.

### Bảng giá xe 4 chỗ

| Bậc | Quãng đường | Đơn giá |
|---|---|---:|
| 1 | Đến 1 km | 12.000đ/km |
| 2 | Trên 1 đến 10 km | 15.800đ/km |
| 3 | Trên 10 đến 30 km | 13.600đ/km |
| 4 | Trên 30 km | 11.000đ/km |

### Chạy tay chuyến 12.5 km

Chuyển đổi:

```text
12.5 km = 125 tenths
```

Tính từng bậc:

| Bậc | Quãng đường tính cước | Phép tính | Thành tiền |
|---|---:|---|---:|
| 1 | 1 km | 1 × 12.000 | 12.000đ |
| 2 | 9 km | 9 × 15.800 | 142.200đ |
| 3 | 2.5 km | 2.5 × 13.600 | 34.000đ |
| 4 | 0 km | 0 × 11.000 | 0đ |

Tổng:

```text
12.000 + 142.200 + 34.000 = 188.200đ
```

Kết quả:

```text
12.5 km | bậc 3 | 188.200đ
```

### Vì sao lưu theo đơn vị 0,1 km?

Nếu dùng số thực, các phép tính có thể xuất hiện sai số biểu diễn nhị phân.

Ví dụ: một số thập phân như 0.1 không thể biểu diễn chính xác bằng số thực nhị phân.

Vì vậy, chuyển quãng đường sang số nguyên theo đơn vị 0,1 km giúp:

- Tránh sai số số thực.
- So sánh ngưỡng chính xác.
- Tính toán dễ kiểm soát.
- Đảm bảo các chuyến đúng ngưỡng được xếp vào đúng bậc.

## 5. Thêm bậc mới; Big-O

### Khi thêm một bậc mới

Với cách sử dụng bisect và dữ liệu bảng:

- Thêm ngưỡng mới vào LIMITS.
- Thêm đơn giá tương ứng vào danh sách RATES của từng loại xe.

Không cần sửa hàm tier_of vì hàm tự tra cứu theo danh sách LIMITS.

Không cần thêm một nhánh if/elif mới để xác định bậc.

Lưu ý: Phần tính cước phải duyệt đủ số bậc theo bảng giá, do đó số vòng lặp tính cước sẽ tăng khi thêm bậc.

### So sánh với if/elif

| Tiêu chí | if/elif | bisect |
|---|---|---|
| Xác định bậc | Viết nhiều điều kiện | Tra cứu danh sách ngưỡng |
| Thêm bậc | Sửa chuỗi điều kiện | Thêm ngưỡng và đơn giá |
| Dễ bảo trì | Khó hơn khi có nhiều bậc | Dễ bảo trì hơn |
| Độ phức tạp tra bậc | O(n) trong trường hợp xấu | O(log n) |

### Độ phức tạp

- `check_car`: O(1) với số loại xe cố định.
- `parse_km`: O(n), với n là độ dài chuỗi nhập.
- `tier_of`: O(log n), với n là số ngưỡng.
- `fare`: O(n), với n là số bậc cước.
- `many_trips`: O(m × n), với m là số chuyến và n là số bậc cước.

Riêng `tier_of` sử dụng bisect_left nên không cần duyệt toàn bộ danh sách ngưỡng.

Với 100.000 chuyến và chỉ có 3 ngưỡng, việc tra cứu bậc rất nhanh.
