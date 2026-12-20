# Phân tích và thiết kế: điểm đánh giá tài xế

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `averages_v1` | `ratings`: `list[tuple[str, Any]]`; `drivers`: `list[str]` | `dict[str, tuple[float, int]]` theo thứ tự `drivers`, điểm làm tròn 2 chữ số | Số sao sai (`0`, `6`, `4.5`, `"5"`): bỏ qua; chưa có đánh giá: `(None, 0)`; khác hoa/thường hoặc có khoảng trắng: chuẩn hóa; tài xế ngoài `drivers`: không xuất hiện |
| `averages_v2` | `ratings`: `list[tuple[str, Any]]`; `drivers`: `list[str]` | `dict[str, tuple[float, int]]` giống hệt `averages_v1` | Giống `averages_v1` trên mọi bẫy |
| `warning_lines` | `ratings`: `list[tuple[str, Any]]`; `drivers`: `list[str]`; `threshold`: `float` | `list[str]` gồm các dòng `TX...: X.XX sao (N đánh giá) - cần nhắc nhở` cho tài xế có `count >= 3` và `avg < threshold` | Chưa có đánh giá hoặc chỉ có `1–2` đánh giá thấp: không bị nhắc; nếu không có ai cần nhắc: `["Không có tài xế cần nhắc nhở"]` |

## 2. Giải pháp 1

**Ý tưởng:** Với từng tài xế trong `drivers`, duyệt lại toàn bộ danh sách `ratings` để lọc các đánh giá trùng mã tài xế (sau chuẩn hóa) và có số sao hợp lệ. Cộng dồn tổng sao và số lượng, cuối cùng tính trung bình làm tròn 2 chữ số (hoặc `(None, 0)` nếu chưa có đánh giá hợp lệ).

**Minh họa trên ví dụ ở mục 1:**
- `TX1001`: quét 12 đánh giá → nhận `5, 4, 5` → `(4.67, 3)`
- `TX1002`: quét 12 đánh giá → nhận `3, 4, 3` (bỏ `0`) → `(3.33, 3)`
- `TX1003`: quét 12 đánh giá → nhận `4, 3, 4` (bỏ `6`) → `(3.67, 3)`
- `TX1004`: quét 12 đánh giá → không có đánh giá → `(None, 0)`

**Mã giả:**
```text
result = {}
cho mỗi raw_driver trong drivers:
    driver = normalize(raw_driver)
    total = 0; count = 0
    cho mỗi (raw_code, stars) trong ratings:
        nếu normalize(raw_code) == driver và is_valid_stars(stars):
            total += stars
            count += 1
    result[driver] = (round(total / count, 2), count) nếu count > 0 ngược lại (None, 0)
trả về result
