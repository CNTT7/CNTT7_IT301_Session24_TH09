"""Chương trình menu dòng lệnh xếp hạng tài xế Lalamove. Chạy: python main.py"""
from xep_hang_tai_xe import make_drivers, parse_number, slow_ranks, fast_ranks, ranking, add_driver, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LALAMOVE - XẾP HẠNG TÀI XẾ THEO SỐ CHUYẾN =====")
    print("1. Xem bảng xếp hạng")
    print("2. Thêm tài xế")
    print("3. Đối chiếu bản cũ và bản mới")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu dùng bản mới; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    drivers = make_drivers()
    codes = {code for code, count in drivers}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                for rank, code, count in ranking(drivers):
                    print("Hạng %d | %s | %d chuyến" % (rank, code, count))
                print("Có %d tài xế" % len(drivers))
            case "2":
                code = input("Mã tài xế: ").strip()
                count_text = input("Số chuyến: ").strip()
                try:
                    normalized, count = add_driver(drivers, codes, code, count_text)
                    print("Đã thêm %s: %d chuyến" % (normalized, count))
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "3":
                try:
                    seed = parse_number(input("Hạt giống: ").strip(), 0, 9999, "Hạt giống")
                    rounds = parse_number(input("Số bộ: ").strip(), 1, 5000, "Số bộ")
                    wrong, first_case = compare(slow_ranks, fast_ranks, seed, rounds)
                    if wrong == 0:
                        print("Hạt giống %d: bản mới khớp bản cũ ở cả %d bộ" % (seed, rounds))
                    else:
                        print("Hạt giống %d: lệch %d/%d bộ, bộ lệch đầu tiên %s" % (seed, wrong, rounds, first_case))
                except ValueError as error:
                    print("Lỗi: " + str(error))
            case "4":
                print("n | bản cũ (ms) | bản mới (ms)")
                for n, old_ms, new_ms in benchmark():
                    print("n=%d | %g | %g" % (n, old_ms, new_ms))
            case "5":
                print("Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
