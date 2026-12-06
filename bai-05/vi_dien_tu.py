import timeit

RECURSION_SAFE = 500
SAMPLE_TXS = [
    ["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000], ["ZP005", "CHI", 89000], ["ZP006", "CHI", 35000],
]


def make_txs():
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    if i >= len(txs):
        return 0
    so_tien = txs[i][2] if txs[i][1] == "NAP" else -txs[i][2]
    return so_tien + net_rec(txs, i + 1)


def net_loop(txs):
    tong = 0
    for gd in txs:
        tong += gd[2] if gd[1] == "NAP" else -gd[2]
    return tong


def balance(txs):
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"
    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    if i >= len(txs):
        return None
    sau = largest_spend(txs, i + 1)
    hien_tai = txs[i]
    if hien_tai[1] != "CHI":
        return sau
    if sau is None or hien_tai[2] >= sau[2]:
        return hien_tai
    return sau


def add_tx(txs, kind_text, amount_text):
    loai = kind_text.strip().upper()
    if loai not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")
    so_chuoi = amount_text.strip()
    if not so_chuoi.isdigit() or int(so_chuoi) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    so_tien = int(so_chuoi)
    so_du_hien_tai = net_loop(txs)
    if loai == "CHI" and so_tien > so_du_hien_tai:
        raise ValueError(f"Số dư không đủ: còn {money(so_du_hien_tai)}")
    ma_gd = f"ZP{len(txs) + 1:03d}"
    gd_moi = [ma_gd, loai, so_tien]
    txs.append(gd_moi)
    return gd_moi


def benchmark(sizes, number=20):
    ket_qua = []
    for n in sizes:
        du_lieu = make_big_txs(n)
        ms_rec = timeit.timeit(lambda: net_rec(du_lieu), number=number) / number * 1000
        ms_loop = timeit.timeit(lambda: net_loop(du_lieu), number=number) / number * 1000
        ket_qua.append((n, ms_rec, ms_loop))
    return ket_qua


def recursion_fails(n):
    du_lieu = make_big_txs(n)
    try:
        net_rec(du_lieu)
        return False
    except RecursionError:
        return True