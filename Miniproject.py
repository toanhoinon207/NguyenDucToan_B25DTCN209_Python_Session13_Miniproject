parking_lot = []
auto_id = 1

while True:
    print("""
================================================
         QUẢN LÝ BÃI XE - SMART PARKING
================================================
    1. Check-in (Đăng ký xe vào)
    2. Báo cáo tồn kho (Hiển thị danh sách)
    3. Tìm kiếm xe (Theo biển số)
    4. Check-out (Xử lý xe ra & Tính phí)
    5. Thoát chương trình
================================================
""")
    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))
        if choice == 1:
            while True:
                plate = input("Nhập biển số: ").strip().upper()
                if plate == "":
                    print("[Lỗi]: Biển số không được để trống!")
                    continue
                found = False
                for vehicle in parking_lot:
                    if vehicle["plate"].upper() == plate:
                        found = True
                        break
                if found:
                    print("[Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
                    continue
                break
            while True:
                vehicle_type = int(input("Nhập loại xe (1-Xe máy, 2-Ô tô): "))
                if vehicle_type not in [1, 2]:
                    print("[Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!")
                    continue
                break
            while True:
                entry_time = int(input("Nhập giờ vào (0-24): "))
                if not (0 <= entry_time <= 24):
                    print("[Lỗi]: Giờ vào phải nằm trong khoảng 0-24!")
                    continue
                break
            new_vehicle = {
                "id": auto_id,
                "plate": plate,
                "type": vehicle_type,
                "entry_time": entry_time
            }
            parking_lot.append(new_vehicle)
            auto_id += 1
            print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")
        elif choice == 2:
            if len(parking_lot) == 0:
                print("[Thông báo: Bãi xe hiện đang trống!]")
                continue
            print(f"\n{'ID':<6} | {'Biển số xe':<15} | {'Loại xe':<12} | {'Giờ vào':<5}")
            print("---------------------------------------------------")
            for vehicle in parking_lot:
                vehicle_name = ("Xe máy" if vehicle["type"] == 1 else "Ô tô")
                print(f"{vehicle['id']:<6} | {vehicle['plate']:<15} | {vehicle_name:<12} | {vehicle['entry_time']:<5}")
        elif choice == 3:
            if len(parking_lot) == 0:
                print("[Bãi xe hiện đang trống]")
                continue
            plate = input("Nhập biển số xe cần tìm: ").strip().upper()
            found = False
            for vehicle in parking_lot:
                if vehicle["plate"].upper() == plate:
                    found = True
                    vehicle_name = ("Xe máy" if vehicle["type"] == 1 else "Ô tô")
                    print(f"\n{'ID':<6} | {'Biển số xe':<15} | {'Loại xe':<12} | {'Giờ vào':<5}")
                    print("---------------------------------------------------")
                    print(f"{vehicle['id']:<6} | {vehicle['plate']:<15} | {vehicle_name:<12} | {vehicle['entry_time']:<5}")
                    break
            if not found:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
        elif choice == 4:
            if len(parking_lot) == 0:
                print("[Bãi xe hiện đang trống]")
                continue
            plate = input("Nhập biển số cần ra: ").strip().upper()
            found = False
            for vehicle in parking_lot:
                if vehicle["plate"].upper() == plate:
                    found = True
                    while True:
                        exit_time = int(input("Nhập giờ ra: "))
                        if exit_time < 0 or exit_time > 24:
                            print("[Lỗi]: Giờ ra phải nằm trong khoảng 0-24!")
                            continue
                        if exit_time < vehicle["entry_time"]:
                            print("[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!")
                            continue
                        break
                    parking_time = (exit_time - vehicle["entry_time"])
                    if vehicle["type"] == 1:
                        fee = parking_time * 5000
                    else:
                        fee = parking_time * 10000
                    parking_lot.remove(vehicle)
                    print(f"Tổng phí phải trả: {fee} VNĐ")
                    print(f"[Thành công]: Đã xóa xe ID {vehicle['id']} thành công!")
                    break
            if not found:
                print(f"[Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!")
                continue
        elif choice == 5:
            print("Thoát chương trình!")
            break
        else:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
    except ValueError:
        print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")