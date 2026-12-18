
# ma_khuyen_mai.py
"""Làm sạch danh sách mã khuyến mãi Xanh SM."""

import time


def clean_codes(codes):
    """Làm sạch mã, bỏ trùng và giữ thứ tự xuất hiện."""
    seen = set()
    result = []

    for code in codes:
        code = code.strip().upper()

        if code and code not in seen:
            seen.add(code)
            result.append(code)

    return result


def new_codes(existing, incoming):
    """Lấy mã mới chưa có trong hệ thống."""
    old = set(clean_codes(existing))
    incoming_clean = clean_codes(incoming)

    result = []

    for code in incoming_clean:
        if code not in old:
            result.append(code)
            old.add(code)

    return result


def old_new_codes(existing, incoming):
    """Mô phỏng thuật toán cũ để so sánh hiệu năng."""
    old = list(set(code.strip() for code in existing))
    new = list(set(code.strip() for code in incoming))

    return [code for code in new if code not in old]


def measure_performance():
    print("\n===== ĐO HIỆU NĂNG =====")

    for size in [5000, 10000, 20000]:
        old = ["M%06d" % i for i in range(size)]

        incoming = [
            "M%06d" % i
            for i in range(size // 2, size + size // 2)
        ]

        start = time.perf_counter()
        old_new_codes(old, incoming)
        before = time.perf_counter() - start

        start = time.perf_counter()
        new_codes(old, incoming)
        after = time.perf_counter() - start

        print(f"\nKích thước: {size}")
        print(f"Trước khi sửa: {before:.6f} giây")
        print(f"Sau khi sửa:   {after:.6f} giây")


if __name__ == "__main__":
    batch = [
        "XANH50", " xanhtet ", "GIAM20", "",
        "XANH50", "Giam20 ", "SANBAY", "   "
    ]

    print("Sau khi làm sạch:", clean_codes(batch))

    print(
        "Mã mới:",
        new_codes(
            ["GIAM20", "sanbay"],
            ["SANBAY", "DEMMUA", "giam20", "DEMMUA", "MUAXUAN"]
        )
    )

    old = ["M%06d" % i for i in range(60000)]
    incoming = ["M%06d" % i for i in range(30000, 90000)]

    print("Đợt lớn:", len(new_codes(old, incoming)), "mã mới")

    measure_performance()
