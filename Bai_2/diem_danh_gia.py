"""Điểm đánh giá trung bình của tài xế Xanh SM và cảnh báo tài xế cần nhắc nhở."""


def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def is_valid_stars(stars):
    """Có sẵn. Số sao hợp lệ: số nguyên từ 1 đến 5."""
    return isinstance(stars, int) and 1 <= stars <= 5


def averages_v1(ratings, drivers):
    """Giải pháp 1: dict tài xế -> (trung bình làm tròn 2 chữ số, số đánh giá hợp lệ); chưa có đánh giá thì (None, 0)."""
    result = {}

    for driver in drivers:
        driver_code = normalize(driver)
        total = 0
        count = 0

        for code, stars in ratings:
            if normalize(code) == driver_code and is_valid_stars(stars):
                total += stars
                count += 1

        if count == 0:
            result[driver_code] = (None, 0)
        else:
            result[driver_code] = (round(total / count, 2), count)

    return result


def averages_v2(ratings, drivers):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    totals = {}

    # Khởi tạo những tài xế cần xét.
    for driver in drivers:
        driver_code = normalize(driver)

        if driver_code not in totals:
            totals[driver_code] = [0, 0]

    # Duyệt từng đánh giá và cập nhật tổng điểm, số lượt hợp lệ.
    for code, stars in ratings:
        driver_code = normalize(code)

        if driver_code in totals and is_valid_stars(stars):
            totals[driver_code][0] += stars
            totals[driver_code][1] += 1

    # Tính trung bình theo thứ tự tài xế được đưa vào.
    result = {}

    for driver_code, values in totals.items():
        total = values[0]
        count = values[1]

        if count == 0:
            result[driver_code] = (None, 0)
        else:
            result[driver_code] = (round(total / count, 2), count)

    return result


def warning_lines(ratings, drivers, threshold):
    """Dòng cảnh báo cho tài xế có ít nhất 3 đánh giá hợp lệ và trung bình dưới threshold."""
    averages = averages_v2(ratings, drivers)
    result = []

    for driver_code, values in averages.items():
        average = values[0]
        count = values[1]

        if count >= 3 and average < threshold:
            result.append(
                f"{driver_code}: {average} sao ({count} đánh giá) - cần nhắc nhở"
            )

    if not result:
        return ["Không có tài xế cần nhắc nhở"]

    return result


if __name__ == "__main__":
    ratings = [
        ("TX1001", 5),
        ("TX1002", 3),
        ("tx1001 ", 4),
        ("TX1003", 4),
        ("TX1002", 4),
        ("TX1002", 3),
        ("TX1003", 6),
        ("TX1003", 3),
        ("TX1002", 0),
        ("TX1009", 5),
        ("TX1003", 4),
        ("TX1001", 5),
    ]
    drivers = ["TX1001", "TX1002", "TX1003", "TX1004"]
    print(averages_v2(ratings, drivers))
    for line in warning_lines(ratings, drivers, 3.8):
        print(line)
    print(averages_v1(ratings, drivers) == averages_v2(ratings, drivers))
