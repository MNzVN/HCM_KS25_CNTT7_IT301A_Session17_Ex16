"""Giá trung vị của tuyến từ hai kênh bán vé FUTA: hai giải pháp."""


def median_v1(a, b):
    """Trung vị của mọi giá trong hai list đã xếp tăng dần a, b (tổng số giá >= 1); không sửa a, b.

    Ý tưởng (Giải pháp 1 - Trộn toàn bộ): Dùng bước merge của Merge sort để trộn hai list a, b
    thành một list mới đã xếp tăng dần `merged`, sau đó lấy phần tử giữa (lẻ) hoặc trung bình cộng
    của hai phần tử giữa (chẵn).
    Độ phức tạp: Thời gian O(n + m); bộ nhớ phụ O(n + m).
    """
    n, m = len(a), len(b)
    merged = []
    i = j = 0

    while i < n and j < m:
        if a[i] <= b[j]:
            merged.append(a[i])
            i += 1
        else:
            merged.append(b[j])
            j += 1

    if i < n:
        merged.extend(a[i:])
    if j < m:
        merged.extend(b[j:])

    total = n + m
    mid = total // 2
    if total % 2 == 1:
        return merged[mid]
    return (merged[mid - 1] + merged[mid]) / 2


def median_v2(a, b):
    """Như median_v1 nhưng làm theo cách khác.

    Ý tưởng (Giải pháp 2 - Hai con trỏ dừng ngay ở giữa): Chỉ cần đi tới chỉ số mid = (n + m) // 2
    mà không cần tạo list trộn. Dùng hai biến `prev` và `curr` giữ 2 giá trị được lấy gần nhất;
    tới đúng bước `mid` thì dừng sớm và tính trung vị ngay.
    Độ phức tạp: Thời gian O((n + m) / 2) = O(n + m) nhưng nhanh hơn; bộ nhớ phụ O(1).
    """
    n, m = len(a), len(b)
    total = n + m
    mid = total // 2

    i = j = 0
    prev = curr = 0

    for _ in range(mid + 1):
        prev = curr
        # Bẫy 2: Nếu a còn phần tử và (b đã hết hoặc a[i] <= b[j]) thì lấy từ a
        if i < n and (j >= m or a[i] <= b[j]):
            curr = a[i]
            i += 1
        else:
            curr = b[j]
            j += 1

    if total % 2 == 1:
        return curr
    return (prev + curr) / 2


def median_line(a, b):
    """Dòng hiển thị giá trung vị, dùng giải pháp đã chọn (median_v2)."""
    if not a and not b:
        return "Không có dữ liệu giá"

    val = median_v2(a, b)
    # Số nguyên in không có phần thập phân; số lẻ in 1 chữ số thập phân
    if val == int(val):
        return f"Giá trung vị: {int(val)} nghìn"
    return f"Giá trung vị: {val:.1f} nghìn"


if __name__ == "__main__":
    app = [250, 260, 290, 310]
    agency = [240, 275, 280]
    print(median_v1(app, agency), median_v2(app, agency), "|", median_line(app, agency))
    print(median_line(app, agency + [300]))
    print(median_line([], [270]), "|", median_line([], []))
    print("Dữ liệu gốc:", app, agency)