"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    ma = code.strip().upper(
    )                       # bẫy: mã viết khác kiểu vẫn chuẩn hóa về một dạng
    if len(ma) != 6 or ma[:3] != "DMX" or not ma[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    if any(san_pham[0] == ma for san_pham in products):
        raise ValueError(f"Mã đã có: {ma}")
    ten = name.strip()
    if not ten:
        raise ValueError("Tên sản phẩm không được để trống")
    if not price_text.strip().isdigit() or not (10 <= int(price_text) <= 100000):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    gia = int(price_text)
    products.append([ma, ten, gia])
    return ma


def _beFORE(san_pham_a, san_pham_b):
    """Quy tắc xếp: giá tăng dần; cùng giá thì mã nhỏ hơn (so sánh chuỗi) đứng trước."""
    if san_pham_a[2] != san_pham_b[2]:
        return san_pham_a[2] < san_pham_b[2]
    return san_pham_a[0] < san_pham_b[0]


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    # xếp bản chép, danh sách gốc giữ nguyên (bẫy 4, 5)
    rows = [sp[:] for sp in products]
    so_lan_so = 0
    n = len(rows)

    if algorithm == "selection":
        # Selection sort: mỗi lượt chọn phần tử nhỏ nhất còn lại đưa về đầu lượt
        for i in range(n - 1):
            vi_tri_nho = i
            for j in range(i + 1, n):
                so_lan_so += 1                      # mỗi lần so hai sản phẩm đều đếm
                if not _beFORE(rows[vi_tri_nho], rows[j]):
                    vi_tri_nho = j
            if vi_tri_nho != i:
                rows[i], rows[vi_tri_nho] = rows[vi_tri_nho], rows[i]

    elif algorithm == "bubble":
        # Bubble sort có cờ dừng sớm và quét ngắn dần mỗi lượt (bẫy 2: 4950/99/99)
        phan_quet = n - 1
        while phan_quet > 0:
            co_hoan_doi = False
            for j in range(phan_quet):
                so_lan_so += 1
                if not _beFORE(rows[j], rows[j + 1]):
                    rows[j], rows[j + 1] = rows[j + 1], rows[j]
                    co_hoan_doi = True
            if not co_hoan_doi:                     # lượt không còn hoán đổi: lịch đã xếp, dừng sớm
                break
            phan_quet -= 1

    else:  # insertion
        # Insertion sort: chèn từng phần tử vào phần đầu đã xếp; đếm cả lần so thất bại
        for i in range(1, n):
            gia = rows[i]
            j = i - 1
            while j >= 0:
                so_lan_so += 1
                if _beFORE(gia, rows[j]):
                    rows[j + 1] = rows[j]
                    j -= 1
                else:
                    break                           # lần so cho biết chỗ dừng cũng được đếm
            rows[j + 1] = gia
    return rows, so_lan_so


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    ket_qua = []
    for n in sizes:
        # Dựng dữ liệu trước, ngoài phần tính giờ (bẫy 4)
        rng = random.Random(5)
        du_lieu = [["DMX%03d" % k, "SP%d" % k, rng.randint(10, 100000)] for k in range(n)]
        dong = [n]
        for thuat_toan in ALGORITHMS:
            ms = timeit.timeit(lambda: sort_products(du_lieu, thuat_toan), number=1)
            dong.append(ms * 1000)
        ket_qua.append(tuple(dong))
    return ket_qua
