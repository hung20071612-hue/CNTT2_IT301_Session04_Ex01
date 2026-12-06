# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem số dư và khoản chi lớn nhất | Chọn `1` (chuỗi `str`) | `Số dư: <tiền> (tính bằng <đệ quy hoặc vòng lặp>, <n> giao dịch)` và `Khoản chi lớn nhất: <mã> <tiền>` (nếu `n <= 500` và có khoản chi) | Lịch sử rỗng -> `Số dư: 0đ (tính bằng đệ quy, 0 giao dịch)`, không có khoản chi lớn nhất; `n > 500` -> tự chuyển sang `vòng lặp` |
| 2. Nạp hoặc chi | Loại giao dịch (`NAP`/`CHI`, `str`), số tiền (`int` dương dạng `str`) | `Đã ghi <mã>. Số dư: <tiền>` | Loại sai -> `Lỗi: Loại phải là NAP hoặc CHI`; tiền sai -> `Lỗi: Số tiền phải là số nguyên dương`; chi vượt số dư -> `Lỗi: Số dư không đủ: còn <tiền>` |
| 3. Nạp lịch sử dài (giả lập) | Chọn `3` (chuỗi `str`) | `Đã nạp lịch sử <n> giao dịch.` | Nạp thêm 20.000 giao dịch vào lịch sử hiện tại |
| 4. Đo đệ quy và vòng lặp | Chọn `4` (chuỗi `str`) | Bảng đo thời gian `n = 200, 400, 800` và dòng `Đệ quy với 5000 giao dịch: gặp RecursionError` | Bắt lỗi an toàn khi gọi đệ quy 5.000 giao dịch |
| 5. Thoát | Chọn `5` (chuỗi `str`) | `Đã đăng xuất ví. Tạm biệt!` | Nhập ngoài 1–5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Chương trình khởi tạo danh sách `txs = make_txs()`, sau đó lặp vô hạn để in menu 5 chức năng và nhận lựa chọn từ người dùng. Nếu chọn `1`, chương trình gọi `balance(txs)` để tính số dư (dùng đệ quy nếu số giao dịch nhỏ hơn hoặc bằng 500, ngược lại dùng vòng lặp) rồi in kết quả kèm khoản chi lớn nhất nếu `len(txs) <= 500` và có giao dịch chi. Nếu chọn `2`, chương trình nhập loại giao dịch và số tiền, gọi `add_tx` để kiểm tra và lưu giao dịch mới, hoặc in thông báo lỗi nếu dữ liệu không hợp lệ. Nếu chọn `3`, chương trình nối thêm 20.000 giao dịch giả lập vào `txs`. Nếu chọn `4`, chương trình đo và in bảng so sánh tốc độ giữa đệ quy và vòng lặp tại các mốc 200, 400, 800 giao dịch rồi kiểm tra ngoại lệ `RecursionError` ở mức 5.000 giao dịch. Nếu chọn `5`, chương trình in lời chào tạm biệt và thoát khỏi vòng lặp.

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch:
net_rec(txs, i=0) -> đợi i=1, cộng +500.000
  net_rec(txs, i=1) -> đợi i=2, cộng -45.000
    net_rec(txs, i=2) -> đợi i=3, cộng -120.000
      net_rec(txs, i=3) -> trả về 0 (cơ sở)

Số khung cùng lúc với n giao dịch, bộ nhớ phụ: Khi chạy với $n$ giao dịch, call stack chứa đồng thời $n + 1$ khung lời gọi từ `i = 0` đến `i = n`, do đó bộ nhớ phụ là $O(n)$.

sys.getrecursionlimit() trên máy của bạn: `1000` (Python 3.10). Vì vậy khi lịch sử có 5.000 giao dịch, số khung lời gọi vượt quá giới hạn 1.000 nên Python dừng chương trình và báo lỗi `RecursionError`.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: Python 3.10

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.087 | 0.028 |
| 400 | 0.168 | 0.054 |
| 800 | 0.345 | 0.106 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | $O(n)$ (chậm hơn vì tốn chi phí tạo khung gọi hàm) | $O(n)$ (nhanh hơn khoảng 3 lần) |
| Bộ nhớ phụ | $O(n)$ (lưu $n + 1$ khung trên call stack) | $O(1)$ (chỉ dùng một biến cộng dồn) |
| An toàn với lịch sử dài | Bị lỗi `RecursionError` khi $n \ge 1000$ | Chạy ổn định với hàng chục nghìn giao dịch |

Vì sao không tăng giới hạn đệ quy: Dùng `sys.setrecursionlimit()` chỉ nâng mức cảnh báo của Python chứ không mở rộng bộ nhớ ngăn xếp thật của hệ điều hành, nên nếu dữ liệu quá lớn chương trình có thể bị sập đột ngột (Segmentation Fault) thay vì báo lỗi an toàn.