"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # Danh sách shop luôn được duy trì theo thứ tự xếp hạng.
        # Mỗi phần tử là một tuple: (mã shop, điểm đánh giá).
        self._ranking = []

        # Dictionary dùng để kiểm tra shop đã tồn tại hay chưa.
        # Key: mã shop, Value: điểm đánh giá.
        # Tra cứu trung bình O(1), thay vì duyệt toàn bộ danh sách.
        self._shops = {}

    def _is_valid_rating(self, rating):
        """Kiểm tra điểm đánh giá nằm trong khoảng 0 đến 5."""
        return (
            isinstance(rating, (int, float))
            and not isinstance(rating, bool)
            and 0 <= rating <= 5
        )

    def _comes_before(self, shop_a, shop_b):
        """
        Kiểm tra shop_a có đứng trước shop_b hay không.

        Quy tắc:
        1. Điểm cao hơn đứng trước.
        2. Nếu bằng điểm, mã shop nhỏ hơn đứng trước.
        """
        code_a, rating_a = shop_a
        code_b, rating_b = shop_b

        if rating_a != rating_b:
            return rating_a > rating_b

        return code_a < code_b

    def _insert_sorted(self, shop):
        """
        Chèn một shop vào đúng vị trí trong bảng xếp hạng.

        Ý tưởng Insertion Sort:
        - Thêm phần tử vào cuối danh sách.
        - Dịch các shop đứng trước nhưng xếp sau shop mới sang phải.
        - Đặt shop mới vào vị trí trống.

        Không sử dụng list.insert().
        """
        self._ranking.append(shop)

        # Vị trí cuối cùng chính là vị trí của shop mới.
        j = len(self._ranking) - 2

        # Dịch các phần tử sang phải để tạo vị trí chèn.
        while j >= 0 and self._comes_before(shop, self._ranking[j]):
            self._ranking[j + 1] = self._ranking[j]
            j -= 1

        # Đưa shop mới vào đúng vị trí.
        self._ranking[j + 1] = shop

    def _remove_shop(self, code):
        """
        Xóa shop khỏi danh sách bằng cách dịch các phần tử.

        Không sử dụng list.remove() hoặc list.pop().
        Dictionary vẫn được quản lý riêng bởi update().
        """
        for i in range(len(self._ranking)):
            if self._ranking[i][0] == code:

                # Dịch các phần tử phía sau sang trái.
                for j in range(i, len(self._ranking) - 1):
                    self._ranking[j] = self._ranking[j + 1]

                # Loại bỏ phần tử cuối đã bị trùng do dịch.
                self._ranking.pop()
                return

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""

        # B1: Chuẩn hóa mã trước khi kiểm tra.
        code = normalize(code)

        # B2: Kiểm tra mã shop.
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"

        # B3: Kiểm tra điểm đánh giá.
        if not self._is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"

        # B4: Kiểm tra shop đã tồn tại chưa.
        if code in self._shops:
            return f"Shop đã có: {code}"

        # B5: Lưu điểm vào dictionary.
        self._shops[code] = rating

        # B6: Chèn shop vào đúng vị trí trong bảng xếp hạng.
        self._insert_sorted((code, rating))

        return f"Đã thêm {code}: {rating} sao"

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""

        # B1: Chuẩn hóa mã.
        code = normalize(code)

        # B2: Kiểm tra điểm trước khi tra cứu shop.
        if not self._is_valid_rating(rating):
            return f"Điểm không hợp lệ: {rating}"

        # B3: Kiểm tra shop có tồn tại không.
        if code not in self._shops:
            return f"Không có shop {code}"

        # B4: Lưu lại điểm cũ để tạo thông báo.
        old_rating = self._shops[code]

        # B5: Xóa shop khỏi bảng xếp hạng cũ.
        # Phải xóa trước khi chèn lại để tránh shop xuất hiện hai lần.
        self._remove_shop(code)

        # B6: Cập nhật điểm mới trong dictionary.
        self._shops[code] = rating

        # B7: Chèn shop trở lại đúng vị trí theo điểm mới.
        self._insert_sorted((code, rating))

        return f"Đã cập nhật {code}: {old_rating} -> {rating} sao"

    def top(self, k):
        """List k dòng đầu bảng dạng '1. SL103 4.9 sao'; k <= 0 trả về []."""

        # B1: k không dương thì trả về danh sách rỗng.
        if k <= 0:
            return []

        # B2: Giới hạn số shop cần lấy.
        limit = min(k, len(self._ranking))

        result = []

        # B3: Duyệt k shop đầu tiên.
        for i in range(limit):
            code, rating = self._ranking[i]

            result.append(f"{i + 1}. {code} {rating} sao")

        return result

    def rank_of(self, code):
        """Thông báo hạng của shop dạng 'SL103 đứng thứ 2/4'."""

        # B1: Chuẩn hóa mã.
        code = normalize(code)

        # B2: Kiểm tra shop có tồn tại không.                
        if code not in self._shops:
            return f"Không có shop {code}"

        # B3: Tìm vị trí của shop trong bảng xếp hạng.
        for i in range(len(self._ranking)):
            if self._ranking[i][0] == code:
                return f"{code} đứng thứ {i + 1}/{len(self._ranking)}"


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (
        ("SL101", 4.6),
        ("SL102", 4.9),
        (" sl103 ", 4.6),
        ("SL1A4", 4.0),
        ("SL104", 5.3),
        ("SL101", 3.0),
        ("SL105", 3.8),
    ):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))
