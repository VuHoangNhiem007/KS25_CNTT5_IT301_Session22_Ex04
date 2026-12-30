
"""Tính cước taxi Vinasun theo bậc quãng đường: tra bậc bằng bisect, cước lũy tiến theo từng bậc."""
from bisect import bisect_left

LIMITS = [10, 100, 300]  # Ngưỡng bậc theo đơn vị 0,1 km
RATES = {
    "4": [12000, 15800, 13600, 11000],
    "7": [13000, 17600, 15000, 12400]
}  # Đơn giá đồng/km mỗi bậc
NAMES = {"4": "xe 4 chỗ", "7": "xe 7 chỗ"}


def money(value):
    """Có sẵn. 188200 -> "188.200đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def show_km(tenths):
    """Có sẵn. 125 -> "12.5 km"."""
    return "%d.%d km" % (tenths // 10, tenths % 10)


def check_car(text):
    """Loại xe "4" hoặc "7"; trả chuỗi đã bỏ khoảng trắng."""
    car = str(text).strip()

    if car not in RATES:
        raise ValueError("Loại xe phải là 4 hoặc 7")

    return car


def parse_km(text):
    """Đọc quãng đường, trả số nguyên theo đơn vị 0,1 km."""
    import re

    value = str(text).strip()

    # Chỉ chấp nhận số nguyên hoặc số có đúng một chữ số thập phân.
    if not re.fullmatch(r"\d+(?:\.\d)?", value):
        raise ValueError(
            "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )

    # Chuyển sang đơn vị 0,1 km.
    if "." in value:
        whole, decimal = value.split(".")
        tenths = int(whole) * 10 + int(decimal)
    else:
        tenths = int(value) * 10

    if not 1 <= tenths <= 9999:
        raise ValueError(
            "Quãng đường phải từ 0.1 đến 999.9 km, tối đa một chữ số thập phân"
        )

    return tenths


def tier_of(tenths):
    """Trả về bậc từ 0 đến 3 bằng bisect."""
    return bisect_left(LIMITS, tenths)


def fare(car, tenths):
    """Tính cước lũy tiến theo từng bậc."""
    rates = RATES[check_car(car)]

    total = 0
    low = 0

    # Tính phần quãng đường nằm trong từng bậc.
    for k in range(4):
        high = LIMITS[k] if k < len(LIMITS) else tenths

        distance = max(0, min(tenths, high) - low)

        total += distance * rates[k] // 10

        low = high

    return total


def many_trips(car, text):
    """Đọc danh sách chuyến và trả về list (quãng đường, bậc, cước)."""
    car = check_car(car)

    # Tách các chuyến, bỏ những phần rỗng.
    trips = [item.strip() for item in text.split(";") if item.strip()]

    if not trips:
        raise ValueError("Chưa nhập chuyến nào")

    results = []

    for index, trip in enumerate(trips, start=1):
        try:
            tenths = parse_km(trip)
            tier = tier_of(tenths)
            total = fare(car, tenths)

            results.append((tenths, tier, total))

        except ValueError as error:
            raise ValueError("Chuyến thứ %d: %s" % (index, error))

    return results
