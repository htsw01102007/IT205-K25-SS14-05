"""
BẮT ĐẦU redeem_rewards(records):
    Nhập student_id từ bàn phím -> Chuẩn hóa: Cắt khoảng trắng và Viết hoa
    index = find_student(records, student_id)
    NẾU index == -1:
        In ra: "Không tìm thấy hồ sơ học viên!"
        KẾT THÚC HÀM
    Lấy student = records[index]
    
    Nhập points_to_spend (Số điểm cần tiêu)
    KIỂM TRA LỖI (try-catch):
        NẾU points_to_spend không phải số nguyên HOẶC <= 0:
            In ra: "Vui lòng nhập số nguyên dương."
            KẾT THÚC HÀM
            
        NẾU points_to_spend > student['current_points']:
            In ra: "Số dư điểm không đủ để thực hiện giao dịch!"
            KẾT THÚC HÀM
            
        # Hợp lệ
        student['current_points'] = student['current_points'] - points_to_spend
        student['spent_points'] = student['spent_points'] + points_to_spend
        In ra thông báo thành công.
KẾT THÚC
"""
"""
BẮT ĐẦU grade_assignment(records):
    Nhập student_id -> Chuẩn hóa
    index = find_student(records, student_id)
    NẾU index == -1:
        In ra lỗi và KẾT THÚC
    Lấy student = records[index]
    
    Nhập base_points (Điểm gốc)
    KIỂM TRA LỖI (try-catch):
        NẾU base_points <= 0:
            In ra lỗi và KẾT THÚC
            
        # Hợp lệ
        actual_points = base_points * student['multiplier']
        student['current_points'] = student['current_points'] + actual_points
        In ra thông báo thực nhận và báo thành công.
KẾT THÚC
"""

def find_student(records, student_id):
    """Tìm kiếm học viên theo mã, trả về index hoặc -1 nếu không thấy."""
    student_id = student_id.strip().upper()
    for i, student in enumerate(records):
        if student["student_id"] == student_id:
            return i
    return -1

def display_statements(records):
    """Chức năng 1: Hiển thị sao kê điểm số"""
    print("\n--- SAO KÊ ĐIỂM SỐ ---")
    for i, student in enumerate(records, 1):
        points = student["current_points"]
        
        # Xác định trạng thái
        if points < 500:
            status = "Cần tích lũy thêm"
        elif 500 <= points <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"
            
        print(f"{i}. Mã: {student['student_id']} | Tên: {student['name']} | "
              f"Hiện có: {student['current_points']} | Đã tiêu: {student['spent_points']} | "
              f"Hoàn trả: {student['refunded_points']} | Hệ số: x{student['multiplier']} | "
              f"Trạng thái: {status}")
    print("-" * 22)

def redeem_rewards(records):
    """Chức năng 2: Đổi điểm lấy phần thưởng"""
    s_id = input("Nhập mã học viên đổi quà: ")
    idx = find_student(records, s_id)
    
    if idx == -1:
        print("[Lỗi] Không tìm thấy hồ sơ học viên!")
        return
        
    student = records[idx]
    
    try:
        spend = int(input("Nhập số điểm cần tiêu: "))
        if spend <= 0:
            print("[Lỗi] Số điểm cần tiêu phải là số nguyên dương!")
            return
            
        if spend > student["current_points"]:
            print("[Lỗi] Số dư điểm không đủ để thực hiện giao dịch!")
            return
            
        # Xử lý giao dịch
        student["current_points"] -= spend
        student["spent_points"] += spend
        print(f">> Giao dịch thành công! '{student['name']}' đã tiêu {spend} điểm. "
              f"Số dư còn lại: {student['current_points']} điểm.")
              
    except ValueError:
        print("[Lỗi] Định dạng không hợp lệ. Vui lòng nhập số nguyên dương!")

def appeal_score(records):
    """Chức năng 3: Phúc khảo bài thi (Hoàn điểm)"""
    s_id = input("Nhập mã học viên cần phúc khảo: ")
    idx = find_student(records, s_id)
    
    if idx == -1:
        print("[Lỗi] Không tìm thấy hồ sơ học viên!")
        return
        
    student = records[idx]
    
    try:
        refund = int(input("Nhập số điểm hoàn lại: "))
        if refund <= 0:
            print("[Lỗi] Số điểm hoàn phải là số nguyên dương!")
            return
            
        if refund > student["spent_points"]:
            print("[Lỗi] Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
            return
            
        # Xử lý hoàn điểm
        student["spent_points"] -= refund
        student["current_points"] += refund
        student["refunded_points"] += refund
        print(f">> Hoàn điểm thành công! '{student['name']}' được cộng lại {refund} điểm.")
        
    except ValueError:
        print("[Lỗi] Định dạng không hợp lệ. Vui lòng nhập số nguyên dương!")

def activate_multiplier(records):
    """Chức năng 4: Kích hoạt hệ số nhân điểm"""
    s_id = input("Nhập mã học viên nhận hệ số: ")
    idx = find_student(records, s_id)
    
    if idx == -1:
        print("[Lỗi] Không tìm thấy hồ sơ học viên!")
        return
        
    student = records[idx]
    
    try:
        multiplier = float(input("Nhập hệ số nhân mới (1.0 - 3.0): "))
        if 1.0 <= multiplier <= 3.0:
            student["multiplier"] = multiplier
            print(f">> Đã kích hoạt hệ số x{multiplier} cho học viên '{student['name']}'.")
        else:
            print("[Lỗi] Hệ số nhân không hợp lệ. Chỉ chấp nhận số từ 1.0 đến 3.0!")
            
    except ValueError:
        print("[Lỗi] Định dạng không hợp lệ. Vui lòng nhập số!")

def grade_assignment(records):
    """Chức năng 5: Chấm bài (Thêm điểm có hệ số)"""
    s_id = input("Nhập mã học viên vừa nộp bài: ")
    idx = find_student(records, s_id)
    
    if idx == -1:
        print("[Lỗi] Không tìm thấy hồ sơ học viên!")
        return
        
    student = records[idx]
    
    try:
        base_points = int(input("Nhập số điểm gốc đạt được: "))
        if base_points <= 0:
            print("[Lỗi] Điểm gốc phải là số nguyên dương!")
            return
            
        # Tính toán điểm thực nhận
        actual_points = int(base_points * student["multiplier"])
        student["current_points"] += actual_points
        
        print(f">> Hệ số hiện tại của '{student['name']}' là x{student['multiplier']}. "
              f"Điểm thực nhận: {actual_points}.")
        print(f">> Đã cộng {actual_points} điểm vào tài khoản!")
        
    except ValueError:
        print("[Lỗi] Định dạng không hợp lệ. Vui lòng nhập số nguyên dương!")


def main():
    # Khởi tạo mock data
    student_records = [
        {"student_id": "RA01", "name": "Nguyễn Văn Code", "current_points": 1500, "spent_points": 500, "refunded_points": 0, "multiplier": 1.0},
        {"student_id": "RA02", "name": "Trần Thị Bug", "current_points": 800, "spent_points": 1200, "refunded_points": 100, "multiplier": 1.5},
        {"student_id": "RA03", "name": "Lê Văn Fix", "current_points": 300, "spent_points": 0, "refunded_points": 0, "multiplier": 2.0}
    ]

    while True:
        print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ RIKKEI ACADEMY =====")
        print("1. Hiển thị sao kê điểm số")
        print("2. Đổi điểm lấy phần thưởng")
        print("3. Phúc khảo bài thi (Hoàn điểm)")
        print("4. Kích hoạt (Hệ số nhân điểm)")
        print("5. Chấm bài (thêm điểm)")
        print("6. Thoát chương trình")
        print("=====================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == '1':
            display_statements(student_records)
        elif choice == '2':
            redeem_rewards(student_records)
        elif choice == '3':
            appeal_score(student_records)
        elif choice == '4':
            activate_multiplier(student_records)
        elif choice == '5':
            grade_assignment(student_records)
        elif choice == '6':
            print("Cảm ơn bạn đã sử dụng hệ thống! Chào tạm biệt.")
            break
        else:
            print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


main()