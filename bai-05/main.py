from vi_dien_tu import make_txs, make_big_txs, money, balance, largest_spend, add_tx, benchmark, recursion_fails

SIZES = (200, 400, 800)


def show_menu():
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def summary(txs):
    so_du, cach_tinh = balance(txs)
    print(f"Số dư: {money(so_du)} (tính bằng {cach_tinh}, {len(txs)} giao dịch)")
    if len(txs) <= 500:
        chi_lon_nhat = largest_spend(txs)
        if chi_lon_nhat is not None:
            print(f"Khoản chi lớn nhất: {chi_lon_nhat[0]} {money(chi_lon_nhat[2])}")


def benchmark_menu():
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for n, ms_rec, ms_loop in benchmark(SIZES):
        print(f"{n} | {ms_rec:.3f} | {ms_loop:.3f}")
    trang_thai = "gặp RecursionError" if recursion_fails(5000) else "chạy được"
    print(f"Đệ quy với 5000 giao dịch: {trang_thai}")


def main():
    txs = make_txs()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            summary(txs)
        elif chon == "2":
            loai = input("Loại (NAP/CHI): ")
            so_tien = input("Số tiền (đồng): ")
            try:
                gd = add_tx(txs, loai, so_tien)
                so_du, _ = balance(txs)
                print(f"Đã ghi {gd[0]}. Số dư: {money(so_du)}")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chon == "3":
            txs.extend(make_big_txs(20000))
            print(f"Đã nạp lịch sử {len(txs)} giao dịch.")
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print("Đã đăng xuất ví. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()