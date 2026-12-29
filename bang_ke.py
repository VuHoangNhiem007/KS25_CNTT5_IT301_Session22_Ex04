
"""Bảng kê bưu phẩm trong ngày của Viettel Post: trộn danh sách đã xếp của nhiều bưu cục thành một bảng kê."""


def make_offices():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên bưu cục, list (giờ nhận, mã bưu phẩm) đã xếp theo giờ)."""
    return [("Cầu Giấy", [("07:10", "VP1001"), ("08:40", "VP1004"), ("10:05", "VP1007")]),
            ("Hà Đông", [("07:10", "VP1002"), ("09:00", "VP1005")]),
            ("Long Biên", [("06:55", "VP1003"), ("08:40", "VP1006"), ("11:30", "VP1008")])]


def check_time(text):
    """Có sẵn. Giờ dạng HH:MM từ 06:00 đến 21:00; sai thì ValueError."""
    t = text.strip()
    if not (len(t) == 5 and t[2] == ":" and t[:2].isdigit() and t[3:].isdigit()) or int(t[3:]) > 59 \
            or not "06:00" <= t <= "21:00":
        raise ValueError("Giờ phải có dạng HH:MM từ 06:00 đến 21:00")
    return t


def add_parcel(offices, office_text, code, time_text):
    """Thêm bưu phẩm vào cuối bưu cục thứ office_text (đếm từ 1); trả (mã, tên bưu cục).

    Kiểm tra theo thứ tự: số bưu cục, mã (VP và 4 chữ số, không trùng ở mọi bưu cục), giờ, giờ không sớm hơn bưu phẩm cuối.
    """
    # Kiểm tra số thứ tự bưu cục trước tiên.
    office_text = office_text.strip()

    if not office_text.isdigit():
        raise ValueError("Bưu cục phải từ 1 đến 3")

    office_number = int(office_text)

    if office_number < 1 or office_number > len(offices):
        raise ValueError("Bưu cục phải từ 1 đến 3")

    # Chuẩn hóa mã bưu phẩm.
    code = code.strip().upper()

    # Kiểm tra định dạng mã VP và 4 chữ số.
    if len(code) != 6 or not code.startswith("VP") or not code[2:].isdigit():
        raise ValueError("Mã bưu phẩm phải có dạng VP và 4 chữ số")

    # Kiểm tra mã trùng trong tất cả bưu cục.
    if any(code == parcel[1] for _, parcels in offices for parcel in parcels):
        raise ValueError("Mã bưu phẩm đã có: " + code)

    # Kiểm tra định dạng giờ nhận.
    receive_time = check_time(time_text)

    # Lấy bưu cục được chọn.
    office_name, parcels = offices[office_number - 1]

    # Kiểm tra giờ không sớm hơn bưu phẩm cuối.
    if parcels and receive_time < parcels[-1][0]:
        raise ValueError(
            "Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (%s)"
            % parcels[-1][0]
        )

    # Thêm bưu phẩm vào cuối danh sách.
    parcels.append((receive_time, code))

    return code, office_name


def merge_two(left, right):
    """Trộn hai list đã xếp theo giờ thành list MỚI; cùng giờ lấy left trước; trả (list, số phép so sánh)."""
    result = []
    i = 0
    j = 0
    comparisons = 0

    # Trộn khi cả hai danh sách còn phần tử.
    while i < len(left) and j < len(right):
        comparisons += 1

        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Nối phần còn lại của danh sách trái.
    result.extend(left[i:])

    # Nối phần còn lại của danh sách phải.
    result.extend(right[j:])

    return result, comparisons


def merge_all(offices):
    """Bảng kê chung: trộn lần lượt từng bưu cục vào kết quả (bắt đầu từ list rỗng); trả (list MỚI, tổng số phép so sánh).

    Cùng giờ thì bưu phẩm của bưu cục đứng trước trong danh sách đi trước. Không sửa dữ liệu bưu cục.
    """
    result = []
    total_comparisons = 0

    # Trộn lần lượt từng bưu cục theo thứ tự ban đầu.
    for _, parcels in offices:
        result, comparisons = merge_two(result, parcels)
        total_comparisons += comparisons

    return result, total_comparisons


def in_window(offices, start_text, end_text):
    """Các bưu phẩm của bảng kê chung có giờ nhận từ start đến end (tính cả hai đầu)."""
    # Kiểm tra giờ bắt đầu và giờ kết thúc.
    start_time = check_time(start_text)
    end_time = check_time(end_text)

    if start_time > end_time:
        raise ValueError("Giờ bắt đầu không được muộn hơn giờ kết thúc")

    # Tạo bảng kê chung.
    rows, _ = merge_all(offices)

    # Tìm vị trí đầu tiên có giờ >= start_time.
    from bisect import bisect_left

    start_index = bisect_left(rows, (start_time,))

    # Tìm vị trí đầu tiên có giờ > end_time.
    from bisect import bisect_right

    end_index = bisect_right(rows, (end_time, chr(0x10FFFF)))

    # Trả về danh sách mới trong khung giờ.
    return rows[start_index:end_index]
