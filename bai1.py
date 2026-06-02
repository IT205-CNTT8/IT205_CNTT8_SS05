"""(Giải thích lỗi ):

- Vấn đề: nếu vòng lặp ngoài duyệt theo THÁNG và vòng trong duyệt theo CHI NHÁNH,
    thì khi in báo cáo chương trình sẽ liệt kê theo từng tháng, rồi trong mỗi tháng
    liệt kê các chi nhánh — kết quả không gom toàn bộ các tháng của cùng một chi
    nhánh lại với nhau. Điều này làm cho báo cáo KHÔNG ĐÚNG theo nghiệp vụ "gom dữ
    liệu theo chi nhánh".

- Yêu cầu nghiệp: báo cáo phải gom dữ liệu theo chi nhánh, tức là in tất cả
    tháng của Chi nhánh 1 trước, sau đó Chi nhánh 2, ...

- Giải pháp: đổi thứ tự vòng lặp — vòng ngoài duyệt theo `branch`, vòng trong
    duyệt theo `month`. Code dưới đã thực hiện thay đổi này.
"""

branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 12

result = ""

for branch in range(1, branch_count + 1):
        result += f"Chi nhánh {branch}:\n"
        for month in range(1, month_count + 1):
                revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
                result += f"  Tháng {month}: {revenue} triệu đồng\n"
        result += "\n"

print(result)

