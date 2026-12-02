# Phân tích và thiết kế: báo cáo cuối ca The Coffee House

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 Ghi đơn | Chọn món 1-5, số ly 1-20 | Tự sinh mã, in đơn mới | Món/ly sai: `Lỗi: <thông báo>` |
| 2 Báo cáo | Không có | Tổng ly, số món, món bán nhiều ly nhất, 3 mã gần nhất | Sổ rỗng: `Ca này chưa có đơn nào.` |
| 3 Tra cứu | Mã đơn | Thông tin đơn hoặc không tìm thấy | Mã sai định dạng không tìm thấy |
| 4 Benchmark | sizes cố định | Bảng ms cũ/mới | Không có |
| 5 Thoát | Không có | `Đã chốt ca. Hẹn gặp lại!` | Menu sai |

## 2. Các đoạn của report_slow

| Đoạn | Việc làm | Thao tác list | Số bước theo n, d | Big-O |
|---|---|---|---|---|
| Tìm d món | Duyệt đơn, kiểm tra món chưa có | `drinks + [name]` nối list | n*d | O(nd) do copy list |
| Tính ly từng món | Với d món, duyệt lại n đơn | Duyệt lồng | d*n | O(nd) |
| Tổng ly | Duyệt n đơn cộng ly | O(n) | n | O(n) |
| 3 đơn gần nhất | Chèn đầu rồi pop cuối | `insert(0)`, `pop()` | n*k | O(nk), thực tế k=3 |

Đoạn chậm nhất khi n lớn là tìm món và tính tổng ly bằng lồng danh sách, có thể O(n*d); `insert(0)` còn dịch phần tử mỗi lần.

## 3. Thiết kế report_fast

Trong một lượt duyệt, lưu danh sách món xuất hiện trước và mảng tổng ly tương ứng bằng index; không dùng dict/set. Sau cùng lấy món có tổng ly lớn hơn và giữ món xuất hiện trước khi bằng. Duyệt sổ ngược để lấy top đơn gần nhất, không dùng `insert(0)` hoặc `pop(0)`.

## 4. Big-O và số đo

| Bản | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| report_slow | O(nd) (đoạn lồng) | O(n+d) |
| report_fast | O(nd) về tìm tên bằng list trong trường hợp d lớn, thực tế d=30 nên gần O(n); tổng ly và recent O(n) | O(d+k) |

Phiên bản Python, máy đo:

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 5.000 | 8.065 | 2.473 |
| 10.000 | 22.826 | 4.663 |
| 20.000 | 77.072 | 10.997 |

## Nghiên cứu mở rộng

Cách đo thời gian đáng tin:

| Cách đo | Nhỏ nhất | Lớn nhất | Trung vị |
|---|---|---|---|
| 20 lần perf_counter | 21.516 ms | 25.316 ms | 22.261 ms |
| timeit.repeat | 224.018 ms cho 10 lần | 237.474 ms cho 10 lần | 230.615 ms cho 10 lần |

Giải thích: `time.perf_counter` đo thời gian đồng hồ có độ phân giải cao. `timeit.repeat` chạy nhiều lượt, giảm nhiễu. Giá trị nhỏ nhất gần môi trường ít nhiễu nhất; trung vị ít nhạy hơn với ngoại lai. Các lần chênh do lịch CPU, cache, phân trang GC và tải máy.

Nguồn đã đọc:

1. Python Docs: https://docs.python.org/3/library/time.html
2. Python Docs: https://docs.python.org/3/library/timeit.html
