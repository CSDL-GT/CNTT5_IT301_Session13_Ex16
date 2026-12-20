"""Điểm đánh giá trung bình của tài xế Xanh SM và cảnh báo tài xế cần nhắc nhở."""


def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def is_valid_stars(stars):
    """Có sẵn. Số sao hợp lệ: số nguyên từ 1 đến 5."""
    return isinstance(stars, int) and 1 <= stars <= 5


def averages_v1(ratings, drivers):
    """Giải pháp 1 (vòng lặp lồng nhau): O(k * n) thời gian, O(k) bộ nhớ phụ."""
    result = {}
    for raw_driver in drivers:
        driver = normalize(raw_driver)
        total = 0
        count = 0
        for raw_code, stars in ratings:
            if normalize(raw_code) == driver and is_valid_stars(stars):
                total += stars
                count += 1
        result[driver] = (round(total / count, 2), count) if count > 0 else (None, 0)
    return result


def averages_v2(ratings, drivers):
    """Giải pháp 2 (bảng băm, một lượt duyệt ratings): O(n + k) thời gian trung bình, O(k) bộ nhớ phụ."""
    stats = {}
    for raw_driver in drivers:
        driver = normalize(raw_driver)
        stats[driver] = [0, 0]

    for raw_code, stars in ratings:
        if not is_valid_stars(stars):
            continue
        code = normalize(raw_code)
        if code in stats:
            stats[code][0] += stars
            stats[code][1] += 1

    return {
        driver: (round(total / count, 2), count) if count > 0 else (None, 0)
        for driver, (total, count) in stats.items()
    }


def warning_lines(ratings, drivers, threshold):
    """Dòng cảnh báo cho tài xế có ít nhất 3 đánh giá hợp lệ và trung bình dưới threshold."""
    averages = averages_v2(ratings, drivers)
    lines = []
    for driver, (avg, count) in averages.items():
        if count >= 3 and avg < threshold:
            lines.append(f"{driver}: {avg} sao ({count} đánh giá) - cần nhắc nhở")
    if not lines:
        return ["Không có tài xế cần nhắc nhở"]
    return lines



if __name__ == "__main__":
    ratings = [("TX1001", 5), ("TX1002", 3), ("tx1001 ", 4), ("TX1003", 4), ("TX1002", 4), ("TX1002", 3),
               ("TX1003", 6), ("TX1003", 3), ("TX1002", 0), ("TX1009", 5), ("TX1003", 4), ("TX1001", 5)]
    drivers = ["TX1001", "TX1002", "TX1003", "TX1004"]
    print(averages_v2(ratings, drivers))
    for line in warning_lines(ratings, drivers, 3.8):
        print(line)
    print(averages_v1(ratings, drivers) == averages_v2(ratings, drivers))
