parking_lot = []
next_id = 1

while True:
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in xe")
    print("2. Báo cáo tồn kho")
    print("3. Tìm kiếm xe")
    print("4. Check-out xe")
    print("5. Thoát")

    try:
        choice = int(input("Chọn chức năng: "))
    except ValueError:
        print("[Lỗi] Vui lòng nhập số từ 1 đến 5!")
        continue

    if choice == 1:

        plate = input("Nhập biển số xe: ").strip()

        while plate == "":
            print("[Lỗi] Biển số không được để trống!")
            plate = input("Nhập lại biển số xe: ").strip()

        duplicate = False
        for vehicle in parking_lot:
            if vehicle["plate"].lower() == plate.lower():
                duplicate = True
                break

        if duplicate:
            print("[Lỗi] Biển số đã tồn tại trong bãi!")
            continue

        while True:
            try:
                vehicle_type = int(
                    input("Loại xe (1-Xe máy, 2-Ô tô): ")
                )

                if vehicle_type in [1, 2]:
                    break

                print("[Lỗi] Loại xe chỉ được nhập 1 hoặc 2!")

            except ValueError:
                print("[Lỗi] Loại xe phải là số nguyên!")

        while True:
            try:
                entry_time = int(
                    input("Giờ vào (0-23): ")
                )

                if 0 <= entry_time <= 23:
                    break

                print("[Lỗi] Giờ vào phải từ 0 đến 23!")

            except ValueError:
                print("[Lỗi] Giờ vào phải là số nguyên!")

        vehicle = {
            "id": next_id,
            "plate": plate,
            "type": "Xe máy" if vehicle_type == 1 else "Ô tô",
            "entry_time": entry_time
        }

        parking_lot.append(vehicle)
        next_id += 1

        print("Check-in thành công!")

    elif choice == 2:

        if len(parking_lot) == 0:
            print("[Lỗi] Bãi xe hiện đang trống!")
        else:
            print("\nDANH SÁCH XE TRONG BÃI")
            print("-" * 60)

            print(
                f"{'ID':<5}"
                f"{'BIỂN SỐ':<15}"
                f"{'LOẠI XE':<15}"
                f"{'GIỜ VÀO':<10}"
            )

            print("-" * 60)

            for vehicle in parking_lot:
                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<15}"
                    f"{vehicle['type']:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

            print("-" * 60)

    elif choice == 3:

        plate = input("Nhập biển số cần tìm: ").strip()

        while plate == "":
            print("[Lỗi] Biển số không được để trống!")
            plate = input("Nhập lại biển số: ").strip()

        found = None

        for vehicle in parking_lot:
            if vehicle["plate"].lower() == plate.lower():
                found = vehicle
                break

        if found:
            print("\nTHÔNG TIN XE:")
            print(found)
        else:
            print("[Lỗi] Không tìm thấy xe!")

    elif choice == 4:

        plate = input("Nhập biển số xe cần check-out: ").strip()

        while plate == "":
            print("[Lỗi] Biển số không được để trống!")
            plate = input("Nhập lại biển số: ").strip()

        found = None

        for vehicle in parking_lot:
            if vehicle["plate"].lower() == plate.lower():
                found = vehicle
                break

        if found is None:
            print("[Lỗi] Không tìm thấy xe!")
            continue

        while True:
            try:
                exit_time = int(
                    input("Nhập giờ ra (0-23): ")
                )

                if not (0 <= exit_time <= 23):
                    print("[Lỗi] Giờ ra phải từ 0 đến 23!")
                    continue

                if exit_time < found["entry_time"]:
                    print("[Lỗi] Giờ ra phải lớn hơn hoặc bằng giờ vào!")
                    continue

                break

            except ValueError:
                print("[Lỗi] Giờ ra phải là số nguyên!")

        duration = exit_time - found["entry_time"]

        if found["type"] == "Xe máy":
            fee = duration * 5000
        else:
            fee = duration * 10000

        print("\n===== HÓA ĐƠN =====")
        print(f"Biển số : {found['plate']}")
        print(f"Loại xe : {found['type']}")
        print(f"Giờ vào : {found['entry_time']}")
        print(f"Giờ ra  : {exit_time}")
        print(f"Số giờ  : {duration}")
        print(f"Phí gửi : {fee:,} VNĐ")

        parking_lot.remove(found)

        print("Check-out thành công!")

    elif choice == 5:
        print("Đã thoát chương trình!")
        break

    else:
        print("[Lỗi] Lựa chọn không hợp lệ!")