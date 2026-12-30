"""Bảng thi đua tài xế FUTA: xếp nhiều tiêu chí bằng sorted, key và tính ổn định."""

RULES = ("thi đua", "danh bạ")


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def valid_drivers(drivers):
    """Trả (list tài xế hợp lệ, list thông báo bỏ qua); điểm phải từ 0 đến 5, số chuyến không âm."""
    valid = []
    skipped = []
    for code, name, trips, score in drivers:
        if score < 0 or score > 5:
            skipped.append(f"Bỏ qua {code}: điểm {score}")
            continue
        if trips < 0:
            skipped.append(f"Bỏ qua {code}: số chuyến {trips}")
            continue
        valid.append((code, name, trips, score))  # thụt vào trong vòng for
    return valid, skipped


def _sort_drivers(valid, key_rule):
    if key_rule == "thi đua":
        return sorted(valid, key=lambda d: (-d[3], -d[2], d[0]))
    by_code = sorted(valid, key=lambda d: d[0])
    return sorted(by_code, key=lambda d: d[1], reverse=True)


def rank_drivers(drivers, rule):
    """List mã tài xế theo quy tắc; quy tắc sai trả thông báo "Quy tắc không hợp lệ: ..."."""
    key_rule = normalize(rule)
    if key_rule not in RULES:
        return [f"Quy tắc không hợp lệ: {rule}"]

    valid, _ = valid_drivers(drivers)
    ordered = _sort_drivers(valid, key_rule)
    return [d[0] for d in ordered]


def board(drivers, rule, k):
    """Bảng k dòng "1. TX098 Hưng 4.9 điểm, 61 chuyến" sau khi bỏ bản ghi lỗi, rồi các dòng "Bỏ qua ..."."""
    #chuẩn hóa quy tắc
    key_rule = normalize(rule)
    if key_rule not in RULES:
        return [f"Quy tắc không hợp lệ: {rule}"]

    valid, skipped = valid_drivers(drivers)
    ordered = _sort_drivers(valid, key_rule)

    lines = []
    if k > 0:
        for idx, (code, name, trips, score) in enumerate(ordered[:k], start=1):
            lines.append(f"{idx}. {code} {name} {score} điểm, {trips} chuyến")
    lines.extend(skipped)
    return lines


if __name__ == "__main__":
    drivers = [("TX204", "Minh", 52, 4.8), ("TX117", "Khang", 61, 4.9), ("TX309", "Long", 48, 4.8),
               ("TX150", "Minh", 52, 4.8), ("TX221", "Tâm", 40, 4.6), ("TX098", "Hưng", 61, 4.9),
               ("TX999", "Phúc", 30, 5.5)]
    print("\n".join(board(drivers, "Thi đua", 4)))
    print("Danh bạ:", rank_drivers(valid_drivers(drivers)[0], " danh bạ "))
    print(board(drivers, "doanh thu", 3))
    print(len(board(drivers, "thi đua", 0)), len(board(drivers, "thi đua", 99)))