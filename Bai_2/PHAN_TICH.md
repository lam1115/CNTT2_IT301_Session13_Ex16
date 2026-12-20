# Phân tích và thiết kế: điểm đánh giá tài xế

## 1. Input / Output

| Hàm             | Đầu vào (kiểu dữ liệu)                                                                              | Trả về khi hợp lệ                                                                                      | Trả về trong các bẫy                                                                                                                                 |
| --------------- | --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `averages_v1`   | `ratings`: list các tuple `(mã_tài_xế: str, số_sao: int)`; `drivers`: list các mã tài xế kiểu `str` | Dictionary `{mã_chuẩn: (điểm_trung_bình: float, số_lượt: int)}`; điểm trung bình làm tròn 2 chữ số     | Bỏ qua số sao không phải số nguyên từ 1 đến 5; tài xế không có đánh giá hợp lệ nhận `(None, 0)`; bỏ qua đánh giá của tài xế không có trong `drivers` |
| `averages_v2`   | Giống `averages_v1`                                                                                 | Cùng kết quả với `averages_v1`                                                                         | Xử lý các trường hợp sai, rỗng và chuẩn hóa mã giống `averages_v1`                                                                                   |
| `warning_lines` | `ratings`: list; `drivers`: list; `threshold`: số dùng làm ngưỡng điểm trung bình                   | List các chuỗi cảnh báo cho tài xế có ít nhất 3 đánh giá hợp lệ và điểm trung bình nhỏ hơn `threshold` | Nếu không có tài xế cần nhắc nhở, trả về `["Không có tài xế cần nhắc nhở"]`; các đánh giá sai bị bỏ qua                                              |

**Quy tắc chung:** Mã tài xế được chuẩn hóa bằng `normalize()` (xóa khoảng trắng hai đầu và chuyển thành chữ in hoa). Số sao hợp lệ được kiểm tra bằng `is_valid_stars()` (phải là số nguyên từ 1 đến 5).

Ví dụ dùng để phân tích:

```python
ratings = [
    ("TX1001", 5), ("TX1002", 3), ("tx1001 ", 4),
    ("TX1003", 4), ("TX1002", 4), ("TX1002", 3),
    ("TX1003", 6), ("TX1003", 3), ("TX1002", 0),
    ("TX1009", 5), ("TX1003", 4), ("TX1001", 5)
]
drivers = ["TX1001", "TX1002", "TX1003", "TX1004"]
```

## 2. Giải pháp 1

**Ý tưởng:**

Với từng tài xế trong `drivers`, duyệt toàn bộ danh sách `ratings`. Nếu mã tài xế sau khi chuẩn hóa trùng với mã đang xét và số sao hợp lệ thì cộng số sao vào `total`, đồng thời tăng `count`. Sau khi duyệt hết, tính điểm trung bình. Nếu `count` bằng 0 thì lưu `(None, 0)`.

Minh họa trên ví dụ ở mục 1:

- Với `TX1001`: tìm thấy các lượt 5, 4 (mã `tx1001 ` sau chuẩn hóa), 5. Tổng là 14, số lượt là 3, trung bình là 4,67.
- Với `TX1002`: tìm thấy 3, 4, 3. Bỏ qua lượt 0. Tổng là 10, số lượt là 3, trung bình là 3,33.
- Với `TX1003`: tìm thấy 4, 3, 4. Bỏ qua lượt 6. Tổng là 11, số lượt là 3, trung bình là 3,67.
- Với `TX1004`: không có lượt hợp lệ nên kết quả là `(None, 0)`.

**Mã giả:**

```text
Tạo dictionary kết quả

Với mỗi tài xế trong drivers:
    Chuẩn hóa mã tài xế
    total = 0
    count = 0

    Với mỗi lượt đánh giá trong ratings:
        Chuẩn hóa mã trong lượt đánh giá
        Nếu hai mã trùng nhau và số sao hợp lệ:
            total = total + số sao
            count = count + 1

    Nếu count = 0:
        Lưu (None, 0) vào kết quả
    Ngược lại:
        Tính round(total / count, 2)
        Lưu (điểm trung bình, count) vào kết quả

Trả về kết quả
```

Độ phức tạp thời gian: `O(k * n)`, với `k` là số tài xế và `n` là số lượt đánh giá. Bộ nhớ phụ: `O(k)` để lưu kết quả.

## 3. Giải pháp 2

**Ý tưởng:**

Dùng dictionary `totals` để lưu tổng điểm và số lượt đánh giá hợp lệ của từng tài xế. Đầu tiên khởi tạo mỗi tài xế cần xét với `[0, 0]`. Sau đó duyệt `ratings` đúng một lần; nếu mã tài xế có trong dictionary và số sao hợp lệ thì cập nhật tổng điểm và số lượt. Cuối cùng duyệt dictionary để tính trung bình.

Minh họa trên ví dụ ở mục 1:

- Khởi tạo: `TX1001`, `TX1002`, `TX1003`, `TX1004` đều có `[0, 0]`.
- Gặp `("TX1001", 5)`: cập nhật TX1001 thành `[5, 1]`.
- Gặp `("TX1002", 3)`: cập nhật TX1002 thành `[3, 1]`.
- Gặp `("tx1001 ", 4)`: chuẩn hóa mã thành TX1001, cập nhật thành `[9, 2]`.
- Tiếp tục duyệt các lượt hợp lệ để nhận kết quả cuối: TX1001 `[14, 3]`, TX1002 `[10, 3]`, TX1003 `[11, 3]`, TX1004 `[0, 0]`.
- Các lượt có số sao 6, 0 và tài xế TX1009 không thuộc danh sách cần xét nên không cập nhật.

**Mã giả:**

```text
Tạo dictionary totals

Với mỗi tài xế trong drivers:
    Chuẩn hóa mã
    Nếu mã chưa có trong totals:
        totals[mã] = [0, 0]

Với mỗi lượt đánh giá trong ratings:
    Chuẩn hóa mã tài xế
    Nếu mã có trong totals và số sao hợp lệ:
        totals[mã][0] = totals[mã][0] + số sao
        totals[mã][1] = totals[mã][1] + 1

Tạo dictionary kết quả
Với mỗi tài xế trong totals:
    Nếu số lượt bằng 0:
        Lưu (None, 0)
    Ngược lại:
        Lưu (round(tổng điểm / số lượt, 2), số lượt)

Trả về kết quả
```

Độ phức tạp thời gian trung bình: `O(n + k)`, do khởi tạo `k` tài xế, duyệt `n` lượt đánh giá một lần và tạo kết quả cho tối đa `k` tài xế. Tra cứu dictionary trung bình là `O(1)`. Bộ nhớ phụ: `O(k)`.

## 4. Đo thời gian và số thao tác

Dữ liệu đo được tạo sao cho `k = n / 10`; các lượt đánh giá thuộc những tài xế trong danh sách cần xét. Thời gian được đo bằng `timeit`, mỗi bộ dữ liệu chạy một lần.

| Kích thước            | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
| --------------------- | -----------------: | -----------------: | --------------: | --------------: |
| n = 10.000, k = 1.000 |             0,5372 |             0,0028 |      10.000.000 |          10.000 |
| n = 20.000, k = 2.000 |             2,1217 |             0,0054 |      40.000.000 |          20.000 |
| n = 40.000, k = 4.000 |             8,5643 |             0,0109 |     160.000.000 |          40.000 |

**Phiên bản Python và máy đo:**

- Python 3.13.5
- Linux x86_64 (glibc 2.41)
- Đo bằng `timeit`, mỗi kích thước chạy một lần.

Số thao tác ở đây là số lần kiểm tra mã tài xế ở mức thuật toán: giải pháp 1 so sánh mã cho từng cặp tài xế và lượt đánh giá (`k * n`); giải pháp 2 tra cứu dictionary một lần cho mỗi lượt đánh giá (`n`). Không tính các phép so sánh nội bộ khi dictionary xử lý va chạm. Thời gian trên máy Windows có thể khác; nên chạy lại nhiều lần nếu cần số liệu ổn định hơn.

## 5. So sánh

| Tiêu chí             | Giải pháp 1                                                                            | Giải pháp 2                                            |
| -------------------- | -------------------------------------------------------------------------------------- | ------------------------------------------------------ |
| Thời gian (Big-O)    | `O(k * n)`                                                                             | Trung bình `O(n + k)`                                  |
| Bộ nhớ phụ (Big-O)   | `O(k)`                                                                                 | `O(k)`                                                 |
| Kết quả đo           | Chậm hơn rõ rệt khi dữ liệu tăng; khoảng 8,5643 giây ở 40.000 đánh giá và 4.000 tài xế | Nhanh hơn; khoảng 0,0109 giây ở cùng bộ dữ liệu        |
| Dễ đọc, dễ bảo trì   | Cách làm trực tiếp, dễ hình dung nhưng lặp lại việc duyệt danh sách                    | Cần hiểu dictionary nhưng chỉ tổng hợp dữ liệu một lần |
| Phù hợp với bối cảnh | Phù hợp dữ liệu nhỏ hoặc dùng để minh họa cách duyệt cơ bản                            | Phù hợp dữ liệu lớn, cần thống kê nhiều tài xế         |

**Giải pháp được chọn và lý do:**

Chọn giải pháp 2 để tính điểm trong `warning_lines()` vì chỉ cần duyệt danh sách đánh giá một lần, có thời gian trung bình `O(n + k)`. Cách này phù hợp hơn với yêu cầu dữ liệu lớn gồm 200.000 lượt đánh giá và 20.000 tài xế. Giải pháp 1 vẫn được cài đặt để đối chiếu và chứng minh hai cách cho cùng kết quả.

## 6. Chạy tay

Bảng dưới đây theo dõi trạng thái sau mỗi lượt đánh giá. Mỗi ô ghi `tổng điểm/số lượt hợp lệ`. Với giải pháp 1, mỗi lượt được kiểm tra trong lần quét riêng của từng tài xế; với giải pháp 2, trạng thái dictionary được cập nhật ngay khi duyệt lượt đánh giá.

|          Bước | Giải pháp 1                                    | Giải pháp 2                                        |
| ------------: | ---------------------------------------------- | -------------------------------------------------- |
|       Ban đầu | TX1001=0/0; TX1002=0/0; TX1003=0/0; TX1004=0/0 | TX1001=0/0; TX1002=0/0; TX1003=0/0; TX1004=0/0     |
|  1: TX1001, 5 | TX1001 cộng 5                                  | TX1001=5/1                                         |
|  2: TX1002, 3 | TX1002 cộng 3                                  | TX1002=3/1                                         |
| 3: tx1001 , 4 | Chuẩn hóa thành TX1001, cộng 4                 | TX1001=9/2                                         |
|  4: TX1003, 4 | TX1003 cộng 4                                  | TX1003=4/1                                         |
|  5: TX1002, 4 | TX1002 cộng 4                                  | TX1002=7/2                                         |
|  6: TX1002, 3 | TX1002 cộng 3                                  | TX1002=10/3                                        |
|  7: TX1003, 6 | Bỏ qua vì 6 không hợp lệ                       | Không thay đổi vì 6 không hợp lệ                   |
|  8: TX1003, 3 | TX1003 cộng 3                                  | TX1003=7/2                                         |
|  9: TX1002, 0 | Bỏ qua vì 0 không hợp lệ                       | Không thay đổi vì 0 không hợp lệ                   |
| 10: TX1009, 5 | Bỏ qua vì TX1009 không thuộc drivers           | Không thay đổi vì TX1009 không có trong dictionary |
| 11: TX1003, 4 | TX1003 cộng 4                                  | TX1003=11/3                                        |
| 12: TX1001, 5 | TX1001 cộng 5                                  | TX1001=14/3                                        |

Kết quả cuối của cả hai giải pháp:

```python
{
    "TX1001": (4.67, 3),
    "TX1002": (3.33, 3),
    "TX1003": (3.67, 3),
    "TX1004": (None, 0)
}
```

Với `threshold = 3.8`, hai tài xế cần nhắc nhở là TX1002 và TX1003.

**Số phép so sánh:** giải pháp 1 có `4 * 12 = 48` lần so sánh mã tài xế trong ví dụ (4 tài xế, 12 lượt đánh giá); giải pháp 2 có 12 lần tra cứu mã tài xế trong dictionary khi duyệt 12 lượt đánh giá.
