# =====================================================
# PHÂN TÍCH LỖI (CODE REVIEW)
# =====================================================

# 1. Nếu để thuộc tính points là public:
# - Có thể bị gán giá trị âm hoặc chuỗi.
# - Làm sai dữ liệu điểm tích lũy.
# - Các phép toán cộng trừ điểm có thể bị lỗi hoặc crash.

# 2. Để kiểm tra dữ liệu trước khi gán:
# - Dùng @property để đọc dữ liệu.
# - Dùng @points.setter để kiểm tra dữ liệu trước khi cập nhật.

# 3. Hàm is_eligible_for_voucher():
# - Không sử dụng dữ liệu của object.
# - Không cần self.
# - Nếu dùng Instance Method thì phải tạo object mới gọi được.
# => Thiết kế không hợp lý.

# 4. Cách sửa:
# - Dùng @staticmethod.
# - Có thể gọi trực tiếp:
#       MemberCard.is_eligible_for_voucher(250000)
#
# Khác với @classmethod:
# - @staticmethod: không có self và cls.
# - @classmethod: có cls để thao tác với Class Attribute.


class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name

        # Name Mangling
        self.__points = 0

        # Gọi setter để kiểm tra dữ liệu
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):

        if not isinstance(value, int) or value < 0:
            print("Dữ liệu điểm không hợp lệ!")
            return

        self.__points = value

    def add_points(self, amount):

        if not isinstance(amount, int) or amount <= 0:
            print("Số điểm cộng thêm không hợp lệ!")
            return

        self.__points += amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)

print("Điểm ban đầu:", card1.points)

print("\nThử gán điểm = -50")
card1.points = -50

print("Điểm hiện tại:", card1.points)

print("\nCộng thêm 50 điểm")
card1.add_points(50)

print("Điểm hiện tại:", card1.points)

print("\nKiểm tra Voucher:")

result = MemberCard.is_eligible_for_voucher(250000)

print("Hóa đơn 250000 có được tặng Voucher không?", result)