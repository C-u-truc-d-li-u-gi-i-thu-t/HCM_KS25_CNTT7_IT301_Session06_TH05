# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Xử lý dữ liệu sai / biên |
|---|---|---|---|
| Xem sao kê gần nhất | `k`: số giao dịch cần xem | Tối đa `k` giao dịch mới nhất, theo thứ tự mới đến cũ, định dạng `mã | nội dung | số tiền` | `k` không phải số nguyên: báo lỗi chuyển đổi; `k < 0`: yêu cầu số không âm; `k` lớn hơn lịch sử thì in tất cả; lịch sử rỗng thì không in giao dịch nào. |
| Ghi giao dịch | Nội dung và số tiền dạng chuỗi số nguyên có thể có dấu `+`/`-` | Sinh mã tiếp theo, chuẩn hóa nội dung, thêm giao dịch vào cuối lịch sử và thông báo mã/số tiền | Nội dung rỗng: `Nội dung không được để trống`. Số tiền rỗng, chỉ có dấu, không phải số nguyên hoặc bằng 0: `Số tiền phải là số nguyên khác 0 (âm là tiền ra)`. Lịch sử không đổi khi có lỗi. |
| Quan sát dung lượng list | `n` từ 1 đến 100 | Các cặp số phần tử và `sys.getsizeof` mỗi khi list tăng dung lượng | Sai kiểu hoặc ngoài khoảng: `Số phần tử phải là số nguyên từ 1 đến 100`. |
| Đo hai cách | Không nhập; dùng `n = 20.000, 40.000, 80.000` | Thời gian trung bình (ms) dựng sao kê bằng `insert(0, ...)` và đọc từ cuối | Các kích thước cố định trong `SIZES`. |
| Thoát | Chọn `5` | In lời cảm ơn và kết thúc vòng lặp | Lựa chọn menu khác `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử từ `make_txs()`.
2. In menu và đọc lựa chọn trong vòng lặp.
3. Với lựa chọn 1, đọc `k`, gọi `latest_first`, rồi định dạng và in từng giao dịch.
4. Với lựa chọn 2, đọc nội dung và số tiền, gọi `add_tx`; nếu dữ liệu không hợp lệ, bắt `ValueError` và in thông báo lỗi.
5. Với lựa chọn 3, kiểm tra `n` thuộc 1–100 rồi in các mốc dung lượng list.
6. Với lựa chọn 4, gọi `benchmark(SIZES)` và in bảng thời gian.
7. Với lựa chọn 5, in lời cảm ơn và dừng; lựa chọn khác được báo lỗi rồi quay lại menu.

## 3. `insert(0)` và đọc từ cuối

Khi dựng sao kê cho `n` giao dịch bằng `statement_slow`, lần chèn thứ nhất dịch 0 phần tử, lần thứ hai dịch 1, ..., lần thứ `n` dịch `n-1`. Tổng cộng số phần tử bị dịch là `0 + 1 + ... + (n-1) = n(n-1)/2`.

`statement_slow` có thời gian `O(n²)` do mỗi `insert(0, ...)` phải dịch các phần tử đang có. `latest_first` lặp qua chỉ số từ cuối về đầu và `append` vào kết quả nên có thời gian `O(n)` và dùng thêm `O(n)` bộ nhớ. Hàm không sửa lịch sử gốc.

Đo trên Python 3.12.4, Windows 64-bit (mỗi cách chạy một lần; số liệu có thể thay đổi theo máy và tải hệ thống):

| n | `insert(0)` (ms) | Đọc từ cuối (ms) | Tăng khi n gấp đôi (cũ / mới) |
|---:|---:|---:|---:|
| 20.000 | 126.10 | 0.76 | — |
| 40.000 | 628.52 | 2.94 | 4.98× / 3.85× |
| 80.000 | 2,248.79 | 4.49 | 3.58× / 1.53× |

Thời gian thực nghiệm không tăng đều do nhiễu của hệ điều hành, bộ nhớ đệm và bộ cấp phát. Độ phức tạp lý thuyết vẫn dự đoán bản cũ tăng xấp xỉ bốn lần và bản mới xấp xỉ hai lần khi `n` gấp đôi.

## 4. Mốc dung lượng list (n = 40)

Đo bằng `sys.getsizeof` trên cùng máy; byte tăng thêm là chênh lệch so với mốc ngay trước đó.

| Số phần tử | getsizeof (byte) | Tăng thêm (byte) |
|---:|---:|---:|
| 0 | 56 | — |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

`append` tính trung bình nhanh vì list dự trữ trước một vùng chứa nhiều chỗ trống, nên phần lớn lần thêm chỉ ghi phần tử vào chỗ có sẵn. Khi vùng đầy, Python cấp phát vùng lớn hơn và chép các tham chiếu sang đó; lần thêm ấy tốn `O(n)`, nhưng việc tăng dung lượng theo cấp số nhân khiến tổng chi phí chép qua nhiều lần tăng là `O(n)`. Vì vậy chi phí trung bình (amortized) cho mỗi lần `append` là `O(1)`.
