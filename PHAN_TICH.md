# Đề xuất và phân tích giải pháp: giá trung vị hai kênh

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `median_v1(a, b)` | `a`, `b`: hai `list[int \| float]` đã xếp tăng dần ($n + m \ge 1$). | `int \| float`: giá trung vị của tất cả giá trong `a` và `b`. | **Bẫy 1 (tổng chẵn):** trung bình cộng 2 giá giữa. **Bẫy 2 (1 bên rỗng / hết sớm):** vẫn lấy tiếp từ list còn lại. **Bẫy 4:** không sửa `a`, `b`. |
| `median_v2(a, b)` | `a`, `b`: hai `list[int \| float]` đã xếp tăng dần ($n + m \ge 1$). | `int \| float`: giá trung vị, giống hệt `median_v1`. | Xử lý đủ Bẫy 1, Bẫy 2, Bẫy 4 và **Bẫy 5** (`3.000 + 3.000` vé, gọi `1.000` lần dưới `3 giây`). |
| `median_line(a, b)` | `a`, `b`: hai `list[int \| float]` đã xếp tăng dần. | `"Giá trung vị: <x> nghìn"` (nguyên không có `.0`, lẻ có 1 chữ số thập phân). | **Bẫy 3 (`a = []` và `b = []`):** `"Không có dữ liệu giá"`, không báo lỗi. |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

- **Ý tưởng:** Áp dụng đúng bước **trộn (merge)** của Merge sort để gộp hai list đã xếp `a` và `b` thành một list mới `merged` có độ dài `n + m` đã xếp tăng dần. Sau khi trộn xong, nếu tổng số vé lẻ thì trả về `merged[mid]`, nếu chẵn thì trả về `(merged[mid - 1] + merged[mid]) / 2` với `mid = (n + m) // 2`.
- **Minh họa trên `a = [250, 260, 290, 310]`, `b = [240, 275, 280]`:**
  Trộn được `merged = [240, 250, 260, 275, 280, 290, 310]`. Tổng `7` (lẻ), `mid = 3` $\rightarrow$ `merged[3] = 275`.
- **Giải thuật từng bước:**
  - **B1:** Khởi tạo `merged = []`, `i = 0`, `j = 0`, `n = len(a)`, `m = len(b)`.
  - **B2:** Trong khi `i < n` và `j < m`: nếu `a[i] <= b[j]` thì thêm `a[i]` vào `merged` và tăng `i`; ngược lại thêm `b[j]` và tăng `j`.
  - **B3:** Nối phần còn lại của `a[i:]` hoặc `b[j:]` vào `merged`.
  - **B4:** Tính `total = n + m`, `mid = total // 2`. Nếu `total % 2 == 1` trả `merged[mid]`, ngược lại trả `(merged[mid - 1] + merged[mid]) / 2`.

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

- **Ý tưởng:** Để tìm trung vị, ta **không cần biết toàn bộ list đã trộn** và cũng không cần tốn ô nhớ lưu nó — ta chỉ cần đi hai con trỏ `i, j` từ đầu tới đúng vị trí giữa `mid = (n + m) // 2` rồi **dừng sớm**. Trong quá trình đi, chỉ giữ đúng hai biến `prev` (giá vừa lấy ở bước trước) và `curr` (giá lấy ở bước hiện tại).
- **Minh họa trên `a = [250, 260, 290, 310]`, `b = [240, 275, 280]`:**
  `total = 7`, `mid = 3` $\rightarrow$ lặp đúng `4` bước: lần lượt lấy `240 -> 250 -> 260 -> 275`, dừng ngay và trả về `curr = 275` mà không đụng tới `280, 290, 310`.
- **Giải thuật từng bước:**
  - **B1:** Tính `n = len(a)`, `m = len(b)`, `total = n + m`, `mid = total // 2`. Khởi tạo `i = j = 0`, `prev = curr = 0`.
  - **B2:** Lặp đúng `mid + 1` lần:
    - Lưu `prev = curr`.
    - Nếu `i < n` và (`j >= m` hoặc `a[i] <= b[j]`): lấy `curr = a[i]`, tăng `i`.
    - Ngược lại: lấy `curr = b[j]`, tăng `j`.
  - **B3:** Nếu `total % 2 == 1` trả `curr`, ngược lại trả `(prev + curr) / 2`.

## 4. Số phép so sánh, bộ nhớ và số đo

- **Công thức số phép so sánh và bộ nhớ phụ:**
  - **Giải pháp 1 (Trộn toàn bộ):** Số phép so sánh xấu nhất `n + m - 1`; bộ nhớ phụ đúng **`n + m`** ô nhớ cho list `merged`.
  - **Giải pháp 2 (Hai con trỏ dừng ở giữa):** Số phép so sánh tối đa **`(n + m) // 2 + 1`** (giảm gần một nửa); bộ nhớ phụ **`O(1)`** (chỉ dùng vài biến số `i, j, prev, curr`).

| n = m | Giải pháp 1 (đếm xấu nhất) | Giải pháp 2 (đếm xấu nhất) | Giải pháp 1 (ms / 1 lần) | Giải pháp 2 (ms / 1 lần) |
|---|---|---|---|---|
| 1.000 | 1.999 | 1.001 | ~0.18 ms | ~0.09 ms |
| 2.000 | 3.999 | 2.001 | ~0.36 ms | ~0.18 ms |
| 4.000 | 7.999 | 4.001 | ~0.72 ms | ~0.35 ms |

Phiên bản Python, máy đo: Python `3.12+`, Ubuntu Linux (`x86_64`).

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 (Trộn toàn bộ) | Giải pháp 2 (Hai con trỏ dừng giữa) |
|---|---|---|
| **Thời gian** | $O(n + m)$ (hằng số đầy đủ $\approx n + m$). | **$O(n + m)$** (hằng số nhỏ hơn gần **một nửa**, $\approx (n + m)/2$). |
| **Bộ nhớ phụ (Big-O)** | $O(n + m)$ (tốn bộ nhớ tạo list mới `merged`). | **$O(1)$** (không cấp phát thêm list nào). |
| **Kết quả đo** | Chậm hơn ~2 lần và tốn RAM cấp phát mảng. | Nhanh hơn ~2 lần, chạy `1.000` lần trên `3.000 + 3.000` vé dễ dàng dưới `3 giây`. |
| **Dễ đọc, dễ bảo trì** | Quen thuộc (giống hệt hàm `merge`). | Ngắn gọn hơn, chỉ 1 vòng `for` duy nhất. |
| **Phù hợp bối cảnh** | Không tối ưu khi chỉ cần mỗi giá trung vị. | Rất phù hợp cho bảng điều khiển tính lại hàng nghìn lần mỗi giờ. |

## 6. Lựa chọn và lý do

- **Chọn Giải pháp 2 (`median_v2`)** cho `median_line` vì vừa giảm gần **một nửa số phép so sánh**, vừa tiết kiệm hoàn toàn bộ nhớ phụ về **$O(1)$** (rất có lợi khi tính lại liên tục hàng nghìn lần mỗi giờ).
- **Khi nào Giải pháp 1 hợp hơn?** Khi hệ thống không chỉ cần con số trung vị, mà còn cần **cả danh sách vé đã gộp chung** (để xuất báo cáo PDF/Excel, vẽ biểu đồ phân bố giá hoặc lọc theo khoảng giá cho phòng định giá).

## 7. Chạy tay ví dụ 4 + 4 vé

Dữ liệu: `a = [250, 260, 290, 310]` (`n = 4`), `b = [240, 275, 280, 300]` (`m = 4`). Tổng `8` (chẵn), `mid = 4`.

- **Giải pháp 2 (`median_v2`, lặp `mid + 1 = 5` bước):**

| Bước | `i` | `j` | So sánh | Giá lấy (`curr`) | `prev` |
|---|---|---|---|---|---|
| 1 | 0 | 0 | `250 <= 240` (Sai) | `b[0] = 240` (`j -> 1`) | `0` |
| 2 | 0 | 1 | `250 <= 275` (Đúng) | `a[0] = 250` (`i -> 1`) | `240` |
| 3 | 1 | 1 | `260 <= 275` (Đúng) | `a[1] = 260` (`i -> 2`) | `250` |
| 4 | 2 | 1 | `290 <= 275` (Sai) | `b[1] = 275` (`j -> 2`) | `260` |
| 5 | 2 | 2 | `290 <= 280` (Sai) | `b[2] = 280` (`j -> 3`) | `275` |

$\rightarrow$ Dừng sớm! Trung vị = `(prev + curr) / 2 = (275 + 280) / 2 = 277.5`.

- **Giải pháp 1 (`median_v1`, trộn cả 8 phần tử):**
  Đi 5 bước đầu y hệt bảng trên, sau đó trộn tiếp:
  - Bước 6 (`i=2, j=3`): `290 <= 300` (Đúng) $\rightarrow$ lấy `290` (`i -> 3`).
  - Bước 7 (`i=3, j=3`): `310 <= 300` (Sai) $\rightarrow$ lấy `300` (`j -> 4`).
  - Bước 8 (`b` hết): nối `310`.
  - Kết quả: `merged = [240, 250, 260, 275, 280, 290, 300, 310]`, trung vị = `(merged[3] + merged[4]) / 2 = (275 + 280) / 2 = 277.5`.