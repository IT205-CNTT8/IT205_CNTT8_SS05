# 1. Phân tích Input / Output
# Input
# Số lượng chi nhánh (int)
# Số học viên đi học của từng lớp (int)
# Mỗi chi nhánh có 2 lớp học

# Output
# Nếu số học viên < 0:
# "Số học viên không hợp lệ. Vui lòng nhập lại."
# Nếu số học viên = 0:
# "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
# Nếu số học viên >= 20:
# "Lớp học ổn định"
# Nếu số học viên < 20:
# "Lớp cần được nhắc nhở theo dõi"

# 2. Đề xuất giải pháp
# Ý tưởng xử lý
# Dùng vòng lặp for để duyệt qua từng chi nhánh.
# Mỗi chi nhánh tiếp tục dùng vòng lặp for để nhập 2 lớp học.
# Dùng vòng lặp while để kiểm tra dữ liệu hợp lệ:
# Nếu nhập số âm → yêu cầu nhập lại.
# Sau khi dữ liệu hợp lệ:
# Nếu bằng 0 → thông báo lớp vắng toàn bộ.
# Nếu >= 20 → lớp ổn định.
# Nếu < 20 → lớp cần nhắc nhở.

# 3. Thiết kế thuật toán (Pseudocode)
# Nhập số lượng chi nhánh
# Lặp qua từng chi nhánh:
#     In tên chi nhánh
#     Lặp qua 2 lớp học:
#         Lặp đến khi nhập hợp lệ:
#             Nhập số học viên đi học
#             Nếu số học viên < 0:
#                 In thông báo nhập lại
#             Ngược lại:
#                 Thoát vòng lặp
#         Nếu số học viên == 0:
#             In lớp vắng toàn bộ
#         Ngược lại nếu số học viên >= 20:
#             In lớp học ổn định
#         Ngược lại:
#             In lớp cần nhắc nhở

# 4. Code Python hoàn chỉnh

branch_count = int(input("Nhập số lượng chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}:")

    for classroom in range(1, 3):

        while True:
            attendance = int(
                input(f"Nhập số học viên đi học của lớp {classroom}: ")
            )

            if attendance < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break

        if attendance == 0:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            )

        elif attendance >= 20:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp học ổn định"
            )

        else:
            print(
                f"Chi nhánh {branch} - Lớp {classroom}: "
                "Lớp cần được nhắc nhở theo dõi"
            )