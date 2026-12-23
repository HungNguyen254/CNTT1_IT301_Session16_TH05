"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def show_sub_menu():
    """In menu phụ chọn thuật toán."""
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    san_pham = make_products()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-4): ").strip()
        if lua_chon == "1":                                 # Xem sản phẩm theo giá
            show_sub_menu()
            thuat_toan = input("Chọn thuật toán (1-3): ").strip()
            ten = {"1": "selection", "2": "bubble",
                   "3": "insertion"}.get(thuat_toan)
            if ten is None:                                 # menu phụ sai
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                continue
            rows, so_lan_so = sort_products(san_pham, ten)
            for san_pham_row in rows:
                print(
                    f"{san_pham_row[0]} | {san_pham_row[1]} | {san_pham_row[2]} nghìn")
            print(f"Số phép so sánh: {so_lan_so}")
        elif lua_chon == "2":                               # Thêm sản phẩm
            try:
                ma = input("Mã sản phẩm: ")
                ten = input("Tên sản phẩm: ")
                gia = input("Giá (nghìn đồng): ")
                ma = add_product(san_pham, ma, ten, gia)
                print(f"Đã thêm {ma}")
            except ValueError as loi:
                print("Lỗi:", loi)
        elif lua_chon == "3":                               # Đo thời gian ba thuật toán
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for n, t_sel, t_bub, t_ins in bench((500, 1000, 2000)):
                print(f"{n} | {t_sel:.1f} | {t_bub:.1f} | {t_ins:.1f}")
        elif lua_chon == "4":                               # Thoát
            print("Tạm biệt!")
            break
        else:                                               # Menu chính sai
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
