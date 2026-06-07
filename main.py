student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3

def display_grades(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
    
    print("--- BẢNG ĐIỂM SINH VIÊN ---")
    for i, student in enumerate(records, 1):
        dtb = calculate_average(student)
        if dtb >= 8.0:
            rank = "Giỏi"
        elif dtb >= 6.5:
            rank = "Khá"
        elif dtb >= 5.0:
            rank = "Trung bình"
        else:
            rank = "Yếu"
        print(f"{i}. [{student['student_id']}] {student['name']} | Toán: {student['math']} | Lý: {student['physics']} | Hóa: {student['chemistry']} | ĐTB: {dtb:.2f} - {rank}")
    print("-" * 27)

def update_student_score(records):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    found_student = None
    
    for student in records:
        if student["student_id"] == student_id:
            found_student = student
            break
            
    if not found_student:
        print(f"Không tìm thấy sinh viên mang mã {student_id} trong hệ thống!")
        return

    print("Chọn môn học (1-Toán, 2-Lý, 3-Hóa):")
    subject_choice = input().strip()
    
    subject_map = {"1": "math", "2": "physics", "3": "chemistry"}
    subject_name_map = {"1": "Toán", "2": "Lý", "3": "Hóa"}

    if subject_choice not in subject_map:
        print("Lựa chọn không hợp lệ!")
        return

    while True:
        try:
            new_score = float(input("Nhập điểm mới: "))
            if 0 <= new_score <= 10:
                break
            else:
                print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")
        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

    found_student[subject_map[subject_choice]] = new_score
    print(f">> Đã cập nhật điểm {subject_name_map[subject_choice]} của sinh viên '{found_student['name']}' thành {new_score}.")

def generate_report(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    total = len(records)
    passed = 0
    
    for student in records:
        if calculate_average(student) >= 5.0:
            passed += 1
            
    failed = total - passed
    pass_rate = (passed / total) * 100
    fail_rate = (failed / total) * 100

    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {pass_rate:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {fail_rate:.2f}%)")
    print("-" * 22)

def find_valedictorian(records):
    if not records:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return
        
    valedictorian = None
    max_dtb = -1

    for student in records:
        dtb = calculate_average(student)
        if dtb > max_dtb:
            max_dtb = dtb
            valedictorian = student

    print("--- VINH DANH THỦ KHOA ---")
    print(f"Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f"Điểm Trung Bình: {max_dtb:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
    print("-" * 26)

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_grades(student_records)
        elif choice == "2":
            update_student_score(student_records)
        elif choice == "3":
            generate_report(student_records)
        elif choice == "4":
            find_valedictorian(student_records)
        elif choice == "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()