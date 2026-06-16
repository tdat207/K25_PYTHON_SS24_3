"""
Phân tích giải pháp (Bản thô sơ):
1. point_value_vnd làm Class Attribute vì đây là cấu hình chung của toàn hệ thống, mọi thẻ đều áp dụng chung một tỷ giá. Nếu khai báo trong __init__ với self, nó sẽ thành thuộc tính riêng của từng đối tượng. Khi chạy Chức năng 5 để cập nhật tỷ giá mới, ta sẽ phải duyệt qua từng thẻ trong database để sửa rất thủ công, hoặc những thẻ tạo mới sau này sẽ bị lệch tỷ giá so với thẻ cũ.
2. is_valid_card_id nên dùng @staticmethod vì đây là một hàm tiện ích thuần túy, chỉ kiểm tra định dạng chuỗi đầu vào dựa trên tham số truyền vào mà không cần đọc hay ghi dữ liệu gì từ thuộc tính của Class (cls) hay Instance (self). Hoàn toàn không cần khởi tạo một đối tượng thẻ ảo thì mới kiểm tra được.
3. Tính đóng gói bằng thuộc tính private __points giải quyết bài toán chặn đứng việc can thiệp, sửa đổi điểm số lung tung từ bên ngoài (như card.points = 1000). Điểm số tích lũy liên quan trực tiếp đến tài chính của cửa hàng nên bắt buộc phải thay đổi thông qua các phương thức nghiệp vụ có kiểm duyệt là earn_points và redeem_points.
"""

class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) != 4:
            return False
        if not card_id.startswith("RC"):
            return False
        if not card_id[2:].isdigit():
            return False
        return True

    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            return
        
        points_earned = int(bill_amount // 10000)
        self.__points += points_earned
        print(f"\nKhách hàng: {self.name}")
        print(f"Hóa đơn: {bill_amount:,} VNĐ")
        print(f"Số điểm được tích: {points_earned}")
        print(f"Tổng điểm hiện tại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")
        
        if self.__points >= 100 and self.__tier != "VIP":
            self.__tier = "VIP"
            print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            print(f"Hạng thẻ hiện tại: {self.__tier}")

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            print("Số điểm sử dụng phải lớn hơn 0!")
            return
            
        if points_to_use > self.__points:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print("Điểm cũ được giữ nguyên:")
            print(f"Số điểm sau giao dịch: {self.__points}")
            return

        self.__points -= points_to_use
        discount_amount = points_to_use * MemberCard.point_value_vnd
        print(f"\nĐã trừ {points_to_use} điểm.")
        print(f"Khách hàng được giảm giá {discount_amount:,} VNĐ vào hóa đơn!")
        print(f"Số điểm còn lại: {self.__points}")
        print(f"Hạng thẻ hiện tại: {self.__tier}")

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value


cards_database = [
    MemberCard("RC01", "Nguyen Van A"),
    MemberCard("RC02", "Tran Thi B")
]

cards_database[0].earn_points(1500000)
cards_database[1].earn_points(200000)

while True:
    print("===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    
    choice = input("Chọn chức năng (1-6): ").strip()
    
    match choice:
        case "1":
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
            for index, card in enumerate(cards_database):
                print(f"{index + 1}. Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")
        
        case "2":
            print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip().upper()
            
            if not MemberCard.is_valid_card_id(card_id):
                print("Mã thẻ không hợp lệ! Định dạng chuẩn phải là RCxx (Ví dụ: RC03).")
                continue
                
            is_duplicate = False
            for card in cards_database:
                if card.card_id == card_id:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("Mã thẻ đã tồn tại trong hệ thống!")
                print("Vui lòng kiểm tra lại.")
                continue
                
            name = input("Nhập tên khách hàng: ").strip().title()
            if name == "":
                print("Tên khách hàng không được để trống!")
                continue
                
            new_card = MemberCard(card_id, name)
            cards_database.append(new_card)
            print("Đăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {new_card.card_id}")
            print(f"Tên khách hàng: {new_card.name}")
            print(f"Điểm ban đầu: {new_card.points}")
            print(f"Hạng thẻ: {new_card.tier}")
            
        case "3":
            print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip().upper()
            
            target_card = None
            for card in cards_database:
                if card.card_id == card_id:
                    target_card = card
                    break
                    
            if target_card is None:
                print("Không tìm thấy mã thẻ này trong hệ thống!")
                continue
                
            try:
                bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
                target_card.earn_points(bill_amount)
            except ValueError:
                print("Số tiền hóa đơn phải là kiểu số nguyên!")
                
        case "4":
            print("--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip().upper()
            
            target_card = None
            for card in cards_database:
                if card.card_id == card_id:
                    target_card = card
                    break
                    
            if target_card is None:
                print("Không tìm thấy mã thẻ này trong hệ thống!")
                continue
                
            try:
                points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
                target_card.redeem_points(points_to_use)
            except ValueError:
                print("Số điểm sử dụng phải là số nguyên!")
                
        case "5":
            print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            
            try:
                new_value = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                if new_value <= 0:
                    print("Tỷ giá phải lớn hơn 0!")
                    continue
                MemberCard.update_point_value(new_value)
                print("\nCập nhật tỷ giá thành công!")
                print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            except ValueError:
                print("Tỷ giá mới phải là số nguyên!")
                
        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6!")