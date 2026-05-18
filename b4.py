# 1,bối cảnh và vấn đề
# tại khoa cấp cứu của bệnh viện đa khoa, dữ liệu sinh hiệu bệnh nhân cần được nhập nhanh và chính xác để hệ thống monitor theo dõi liên tục. tuy nhiên, trong quá trình nhập liệu có thể xảy ra lỗi do nhập sai định dạng (ví dụ nhập chữ thay vì số). điều này khiến hệ thống không thể xử lý dữ liệu hoặc hiển thị biểu đồ sinh tồn. vì vậy cần xây dựng một module tiếp nhận và chuẩn hóa dữ liệu sinh hiệu để đảm bảo dữ liệu đầu vào luôn đúng kiểu trước khi đưa vào hệ thống.
# yêu cầu nghiệp vụ
# hệ thống cần cho phép nhập các thông tin:
# mã bệnh nhân (string, ví dụ BN999)
# nhiệt độ cơ thể (float, ví dụ 37.5)
# nhịp tim (int, ví dụ 85)
# 2, phân tích yêu cầu và thiết kế giải pháp
# phân tích yêu cầu:
# sau khi nhập, hệ thống phải:

# hiển thị lại thông tin bệnh nhân
# hiển thị giá trị sau khi ép kiểu
# hiển thị kiểu dữ liệu bằng hàm type()
# thông báo dữ liệu hợp lệ

# 3, thiết kế đầu ra
# định dạng đầu ra mong muốn:
# mã bệnh nhân: bn999
# nhiệt độ cơ thể: 37.5 độ c
# kiểu dữ liệu hệ thống ghi nhận: <class 'float'>
# nhịp tim: 85 nhịp/phút
# kiểu dữ liệu hệ thống ghi nhận: <class 'int'>
# thông báo: dữ liệu hợp lệ. màn hình monitor đã sẵn sàng kết nối

# 4, giải pháp kỹ thuật
# phân tích input và output
# input:
# mã bệnh nhân: string
# nhiệt độ cơ thể: input ban đầu là string, sau đó ép sang float
# nhịp tim: input ban đầu là string, sau đó ép sang int

# output:

# thông tin bệnh nhân
# giá trị sau khi ép kiểu
# kiểu dữ liệu thực tế
# thông báo trạng thái hệ thống
# đề xuất giải pháp
# sử dụng input() để nhập dữ liệu từ người dùng
# dùng float() để ép nhiệt độ sang số thực
# dùng int() để ép nhịp tim sang số nguyên
# dùng type() để kiểm tra kiểu dữ liệu sau khi ép
# dùng print() để hiển thị kết quả

# 5, thiết kế thuật toán (pseudocode)
# pseudocode
# bắt đầu chương trình
# nhập mã bệnh nhân
# thử:
# nhập nhiệt độ và ép float
# nhập nhịp tim và ép int
# hiển thị dữ liệu + type()
# in thông báo dữ liệu hợp lệ
# nếu lỗi:
# in thông báo dữ liệu không hợp lệ
# kết thúc chương trình
# code python
print("HỆ THỐNG SINH HIỆU")

patient_id = input("Mã bệnh nhân: ")

temperature = input("Nhiệt độ: ")
heart_rate = input("Nhịp tim: ")

temperature = float(temperature)
heart_rate = int(heart_rate)

print("\n----- KẾT QUẢ -----")
print("Mã BN:", patient_id)
print("Nhiệt độ:", temperature)
print("Kiểu:", type(temperature))
print("Nhịp tim:", heart_rate)
print("Kiểu:", type(heart_rate))