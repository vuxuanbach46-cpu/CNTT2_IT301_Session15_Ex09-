# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

### Giải thích kiểm tra dữ liệu

- Mã shop phải được chuẩn hóa bằng `normalize()` trước khi kiểm tra hoặc tra cứu.
- Mã hợp lệ có dạng `SL` theo sau đúng 3 chữ số.
- Điểm đánh giá phải nằm trong khoảng từ 0 đến 5.
- Không chấp nhận giá trị Boolean (`True`, `False`) làm điểm đánh giá.
- Phương thức `add()` kiểm tra theo thứ tự: mã → điểm → trùng.
- Phương thức `update()` kiểm tra theo thứ tự: điểm → shop tồn tại.

---

## 2. Thiết kế dữ liệu và hàm so sánh

### 2.1. Thiết kế cấu trúc dữ liệu

Sử dụng kết hợp hai cấu trúc dữ liệu: List và Dictionary.

**1. List: `_ranking`**

Lưu danh sách shop theo thứ tự xếp hạng.

Mỗi phần tử là một tuple gồm mã shop và điểm đánh giá.

Ví dụ:

```python
self._ranking = [
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL103", 4.6),
    ("SL105", 3.8)
]
```

Ưu điểm:

- Giữ bảng luôn được sắp xếp.
- Dễ dàng lấy top k shop.
- Có thể chèn shop vào đúng vị trí bằng ý tưởng Insertion Sort.

**2. Dictionary: `_shops`**

Lưu mã shop và điểm đánh giá tương ứng.

Ví dụ:

```python
self._shops = {
    "SL101": 4.6,
    "SL102": 4.9,
    "SL103": 4.6,
    "SL105": 3.8
}
```

Ưu điểm:

- Kiểm tra shop đã tồn tại nhanh.
- Tra cứu shop trung bình O(1).
- Tránh phải duyệt toàn bộ List để kiểm tra mã trùng.

**Kết luận:** List chịu trách nhiệm duy trì thứ hạng, Dictionary chịu trách nhiệm quản lý và tra cứu shop.

### 2.2. Hàm so sánh hai shop

Quy tắc xếp hạng:

1. Điểm đánh giá cao hơn đứng trước.
2. Nếu bằng điểm, mã shop nhỏ hơn theo thứ tự từ điển đứng trước.

Ví dụ:

```python
("SL101", 4.6)
("SL105", 4.6)
("SL109", 4.6)
```

Thứ tự đúng là SL101 → SL105 → SL109.

**Mã giả:**

```text
HÀM comes_before(a, b):

    NẾU điểm_a khác điểm_b:
        TRẢ VỀ điểm_a > điểm_b

    NGƯỢC LẠI:
        TRẢ VỀ mã_a < mã_b
```

**Mã Python:**

```python
def _comes_before(self, shop_a, shop_b):
    code_a, rating_a = shop_a
    code_b, rating_b = shop_b

    if rating_a != rating_b:
        return rating_a > rating_b

    return code_a < code_b
```

### 2.3. Ý tưởng chèn shop vào bảng xếp hạng

Sử dụng ý tưởng Insertion Sort:

1. Thêm shop mới vào cuối List bằng `append()`.
2. So sánh shop mới với các shop đứng trước, từ phải sang trái.
3. Nếu shop mới phải đứng trước shop đang xét thì dịch shop đang xét sang phải một vị trí.
4. Tiếp tục cho đến khi tìm được vị trí phù hợp.
5. Đưa shop mới vào vị trí trống.

Không sử dụng `insert()`, `sort()` hoặc `sorted()`.

---

## 3. Giải thuật update từng bước và lưu đồ

### 3.1. Ý tưởng giải thuật

Khi điểm đánh giá của một shop thay đổi, thứ hạng của shop đó có thể thay đổi theo.

Vì vậy, cần xóa shop khỏi vị trí cũ rồi chèn lại vào vị trí mới.

### 3.2. Các bước thực hiện

**B1:** Nhận mã shop và điểm đánh giá mới.

**B2:** Chuẩn hóa mã shop bằng `normalize()`.

**B3:** Kiểm tra điểm đánh giá có nằm trong khoảng từ 0 đến 5 không. Nếu không hợp lệ, trả về thông báo lỗi và kết thúc.

**B4:** Kiểm tra shop có tồn tại trong Dictionary `_shops` không. Nếu không tồn tại, trả về thông báo lỗi và kết thúc.

**B5:** Lấy điểm đánh giá cũ của shop để sử dụng trong thông báo.

**B6:** Tìm và xóa shop khỏi List `_ranking` bằng cách dịch các phần tử phía sau sang trái một vị trí.

**B7:** Cập nhật điểm mới trong Dictionary `_shops`.

**B8:** Chèn shop trở lại List `_ranking` bằng hàm `_insert_sorted()` để tìm đúng vị trí theo quy tắc xếp hạng.

**B9:** Trả về thông báo cập nhật thành công.

### 3.3. Vì sao phải xóa shop trước khi chèn lại?

Ví dụ:

Bảng ban đầu:

```python
[
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL103", 4.2),
    ("SL105", 3.8)
]
```

Shop SL105 có điểm 3.8, đứng thứ 4.

Khi cập nhật SL105 lên 4.95:

Nếu chỉ chèn shop vào vị trí mới mà không xóa vị trí cũ, bảng sẽ có hai phần tử SL105.

Kết quả sai:

```python
[
    ("SL105", 4.95),
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL103", 4.2),
    ("SL105", 3.8)
]
```

Kết quả đúng sau khi xóa và chèn lại:

```python
[
    ("SL105", 4.95),
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL103", 4.2)
]
```

Như vậy:

- Không xuất hiện shop trùng.
- Tổng số shop không thay đổi.
- Điểm trong List và Dictionary đồng nhất.
- Bảng luôn đúng thứ tự.

### 3.4. Lưu đồ thuật toán update

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Nhận code và rating]
    B --> C[Chuẩn hóa code]
    C --> D{Điểm từ 0 đến 5?}
    D -- Không --> E[Thông báo điểm không hợp lệ]
    E --> K([Kết thúc])
    D -- Có --> F{Shop tồn tại?}
    F -- Không --> G[Thông báo không có shop]
    G --> K
    F -- Có --> H[Lưu điểm cũ]
    H --> I[Xóa shop khỏi List]
    I --> J[Cập nhật điểm trong Dictionary]
    J --> L[Chèn shop vào đúng vị trí]
    L --> M[Thông báo cập nhật thành công]
    M --> K
```

---

## 4. Chạy tay bảy lệnh add

Dữ liệu đầu vào:

```python
("SL101", 4.6)
("SL102", 4.9)
(" sl103 ", 4.6)
("SL1A4", 4.0)
("SL104", 5.3)
("SL101", 3.0)
("SL105", 3.8)
```

| Lệnh                     | Thông báo              | Bảng sau lệnh                                         |
| ------------------------ | ---------------------- | ----------------------------------------------------- |
| 1. `add("SL101", 4.6)`   | Đã thêm SL101: 4.6 sao | SL101 (4.6)                                           |
| 2. `add("SL102", 4.9)`   | Đã thêm SL102: 4.9 sao | SL102 (4.9) → SL101 (4.6)                             |
| 3. `add(" sl103 ", 4.6)` | Đã thêm SL103: 4.6 sao | SL102 (4.9) → SL101 (4.6) → SL103 (4.6)               |
| 4. `add("SL1A4", 4.0)`   | Mã không hợp lệ: SL1A4 | Không thay đổi                                        |
| 5. `add("SL104", 5.3)`   | Điểm không hợp lệ: 5.3 | Không thay đổi                                        |
| 6. `add("SL101", 3.0)`   | Shop đã có: SL101      | Không thay đổi                                        |
| 7. `add("SL105", 3.8)`   | Đã thêm SL105: 3.8 sao | SL102 (4.9) → SL101 (4.6) → SL103 (4.6) → SL105 (3.8) |

### Bảng cuối cùng sau 7 lệnh

| Hạng | Mã shop | Điểm |
| ---- | ------- | ---: |
| 1    | SL102   |  4.9 |
| 2    | SL101   |  4.6 |
| 3    | SL103   |  4.6 |
| 4    | SL105   |  3.8 |

Nhận xét: SL101 và SL103 bằng điểm nên SL101 đứng trước do mã nhỏ hơn theo thứ tự từ điển.

---

## 5. Bộ dữ liệu thử

Các trường hợp kiểm thử được thiết kế để bao phủ đầy đủ 5 bẫy dữ liệu của đề bài.

| STT | Đầu vào                                       | Kết quả mong đợi                                           | Kết quả chạy theo code                               |
| --- | --------------------------------------------- | ---------------------------------------------------------- | ---------------------------------------------------- |
| 1   | `add(" sl103 ", 4.6)`                         | Đã thêm SL103: 4.6 sao                                     | Đã thêm SL103: 4.6 sao                               |
| 2   | Thêm SL109, SL101, SL105 đều có điểm 4.6      | Thứ tự SL101 → SL105 → SL109                               | SL101 → SL105 → SL109                                |
| 3   | `add("SL1A4", 4.0)`                           | Mã không hợp lệ: SL1A4                                     | Mã không hợp lệ: SL1A4                               |
| 4   | `add("SL104", 5.3)`                           | Điểm không hợp lệ: 5.3; bảng không đổi                     | Điểm không hợp lệ: 5.3; bảng không đổi               |
| 5   | `update("SL105", 4.95)` khi SL105 đang có 3.8 | Đã cập nhật SL105: 3.8 -> 4.95 sao; SL105 lên hạng 1       | Đã cập nhật SL105: 3.8 -> 4.95 sao; SL105 lên hạng 1 |
| 6   | `update("SL999", 4.0)`                        | Không có shop SL999                                        | Không có shop SL999                                  |
| 7   | `top(0)` và `top(10)` khi có 4 shop           | `[]` và trả về đủ 4 shop                                   | `[]` và trả về đủ 4 shop                             |
| 8   | Thêm 1.000 shop, cập nhật 2.000 lần           | Hoàn thành dưới 3 giây, bảng đúng thứ tự, không trùng shop | Cần chạy đo thực tế trên máy                         |

### Kiểm tra riêng trường hợp cập nhật

Ban đầu:

```python
[
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL103", 4.6),
    ("SL105", 3.8)
]
```

Cập nhật:

```python
update("SL105", 4.95)
```

Kết quả:

```python
[
    ("SL105", 4.95),
    ("SL102", 4.9),
    ("SL101", 4.6),
    ("SL103", 4.6)
]
```

Kiểm tra:

- Số shop trước cập nhật: 4.
- Số shop sau cập nhật: 4.
- SL105 chỉ xuất hiện một lần.
- Điểm đánh giá mới được cập nhật chính xác.
- Thứ tự bảng đúng quy tắc.

### Kiểm tra dữ liệu lớn

Tạo 1.000 shop có mã khác nhau, sau đó thực hiện 2.000 lần cập nhật điểm.

Các điều kiện cần kiểm tra:

1. Thời gian thực thi nhỏ hơn 3 giây.
2. Tổng số shop vẫn bằng 1.000.
3. Không có mã shop xuất hiện hai lần.
4. Mọi cặp shop liền kề đều đúng thứ tự xếp hạng.
5. Điểm trong List phải khớp với điểm trong Dictionary.

Lưu ý: Thời gian thực tế cần được đo bằng `time.perf_counter()` trên máy chạy bài.

---

## 6. Độ phức tạp

Gọi:

- `n`: Tổng số shop trong bảng.
- `k`: Số shop cần lấy trong phương thức `top(k)`.

### 6.1. Phân tích từng phương thức

| Phương thức | Thời gian   | Bộ nhớ phụ  | Giải thích                                                                                |
| ----------- | ----------- | ----------- | ----------------------------------------------------------------------------------------- |
| `add()`     | O(n)        | O(1)        | Dictionary kiểm tra trùng trung bình O(1), nhưng cần dịch các phần tử để chèn đúng vị trí |
| `update()`  | O(n)        | O(1)        | Tìm shop, xóa shop cũ và chèn lại đều cần tối đa O(n)                                     |
| `top(k)`    | O(min(k,n)) | O(min(k,n)) | Chỉ duyệt và tạo danh sách kết quả gồm tối đa k shop                                      |
| `rank_of()` | O(n)        | O(1)        | Duyệt List để tìm vị trí shop                                                             |

**Giải thích bộ nhớ:**

- `add()`: Không tạo thêm cấu trúc dữ liệu phụ có kích thước tăng theo n. Tuy nhiên, bảng chính tăng thêm một phần tử.
- `update()`: Chỉ sử dụng một số biến tạm và dịch phần tử ngay trong List.
- `top(k)`: Tạo một List mới chứa tối đa k chuỗi kết quả.
- `rank_of()`: Chỉ sử dụng biến đếm và biến vòng lặp.

Tổng bộ nhớ lưu trữ của chương trình là O(n), gồm List `_ranking` và Dictionary `_shops`.

### 6.2. So sánh với cách sắp xếp lại toàn bộ bảng

Có hai cách xử lý khi điểm shop thay đổi:

**Cách 1: Sắp xếp lại toàn bộ bảng bằng Insertion Sort**

Sau mỗi lần cập nhật:

1. Cập nhật điểm shop.
2. Chạy lại Insertion Sort trên toàn bộ n shop.
3. Duy trì bảng theo thứ tự.

Độ phức tạp:

- Trường hợp tốt nhất: O(n).
- Trường hợp trung bình: O(n²).
- Trường hợp xấu nhất: O(n²).

**Cách 2: Xóa shop cũ và chèn lại đúng vị trí**

Sau mỗi lần cập nhật:

1. Tìm shop trong bảng.
2. Xóa shop khỏi vị trí cũ.
3. Cập nhật điểm.
4. Chèn shop vào vị trí mới.

Độ phức tạp:

- Tìm shop: O(n).
- Xóa shop: O(n).
- Chèn shop: O(n).
- Tổng: O(n).

### 6.3. Kết luận

Giải pháp thứ hai phù hợp hơn vì chỉ xử lý shop có điểm thay đổi thay vì sắp xếp lại toàn bộ bảng.

Với 1.000 shop và 2.000 lần cập nhật, mỗi lần cập nhật có độ phức tạp O(n), tổng độ phức tạp là O(2.000 × n).

Trong khi đó, cách sắp xếp lại toàn bộ bảng bằng Insertion Sort có thể đạt O(2.000 × n²) trong trường hợp xấu nhất.

Vì vậy, giải pháp duy trì bảng đã xếp và chèn lại từng shop giúp giảm đáng kể số thao tác khi dữ liệu lớn.
