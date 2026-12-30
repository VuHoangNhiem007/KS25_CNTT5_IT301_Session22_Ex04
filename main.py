
def main():
    """Vòng lặp menu; bắt đầu với xe 4 chỗ; lỗi dữ liệu in Lỗi: <thông báo>."""
    car = "4"

    while True:
        show_menu(car)

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            # Xem bảng cước của loại xe hiện tại.
            show_table(car)

        elif choice == "2":
            # Menu phụ chọn loại xe.
            selected_car = input("Chọn loại xe (4/7): ")

            try:
                car = check_car(selected_car)
                print("Đang tính cho xe %s chỗ" % car)

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "3":
            # Tính cước một chuyến.
            distance = input("Quãng đường (km): ")

            try:
                tenths = parse_km(distance)
                tier = tier_of(tenths)
                total = fare(car, tenths)

                print(
                    "%s | bậc %d | %s"
                    % (show_km(tenths), tier + 1, money(total))
                )

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "4":
            # Tính cước nhiều chuyến.
            distances = input("Nhập các chuyến (cách nhau bằng dấu ;): ")

            try:
                results = many_trips(car, distances)

                total = 0

                # Chỉ in kết quả sau khi tất cả chuyến hợp lệ.
                for tenths, tier, amount in results:
                    print(
                        "%s | bậc %d | %s"
                        % (show_km(tenths), tier + 1, money(amount))
                    )
                    total += amount

                print(
                    "Tổng %d chuyến: %s"
                    % (len(results), money(total))
                )

            except ValueError as error:
                print("Lỗi: " + str(error))

        elif choice == "5":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
