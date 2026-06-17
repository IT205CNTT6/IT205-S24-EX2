class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0
        
        self.points = points

    @property
    def points(self):
        return self.__points

    @points.setter
    def points(self, value):
        if not isinstance(value, int) or value < 0:
            print("Lỗi: Dữ liệu điểm không hợp lệ!")
            return
        self.__points = value

    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.points = self.__points + amount

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000


# --- KỊCH BẢN KIỂM CHỨNG HỆ THỐNG MỚI ---

card1 = MemberCard("Le Van C", 100)

# 1. Thử nghiệm bẫy dữ liệu: Thu ngân gõ nhầm điểm âm hoặc chuỗi
print("\n--- Thử gán điểm lỗi ---")
card1.points = -50
card1.points = "một trăm"

print(f"Khách hàng: {card1.customer_name} | Điểm hiện tại: {card1.points}")

# 2. Thu ngân gọi hàm kiểm tra voucher trực tiếp từ tên Class MemberCard
print("\n--- Kiểm tra điều kiện Voucher ---")
result_250k = MemberCard.is_eligible_for_voucher(250000)
result_150k = MemberCard.is_eligible_for_voucher(150000)

print(f"Hóa đơn 250k có được tặng Voucher không? {result_250k}")
print(f"Hóa đơn 150k có được tặng Voucher không? {result_150k}")