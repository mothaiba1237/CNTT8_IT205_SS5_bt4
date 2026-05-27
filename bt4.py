# PHÂN TÍCH

# Input:
# - Số lượng chi nhánh
# - Số học viên đi học của từng lớp

# Output:
# - Trạng thái của từng lớp
# - Hoặc thông báo lỗi

# Giải pháp:
# - Dùng nested loop duyệt chi nhánh và lớp
# - Dùng while để nhập lại nếu dữ liệu âm
# - Kiểm tra điều kiện để đánh giá lớp


# TRIỂN KHAI CODE

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}")

    for classroom in range(1, 3):

        while True:

            student_count = int(
                input(f"Nhập số học viên đi học của lớp {classroom}: ")
            )

            if student_count < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                continue

            break

        if student_count == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
            continue

        if student_count >= 20:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                f"Lớp học ổn định"
            )

        else:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                f"Lớp cần được nhắc nhở theo dõi"
            )