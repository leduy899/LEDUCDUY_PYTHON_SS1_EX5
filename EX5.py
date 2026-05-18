# Khởi tạo các cấu hình hệ thống và giao diện chào mừng ban đầu
welcome_banner = "BỆNH VIỆN ĐA KHOA SỨC KHỎE VÀNG - KIOSK TỰ PHỤC VỤ"
print("=" * 60)
print(f"{welcome_banner:^60}")
print("=" * 60)
print("Xin chào quý khách! Vui lòng làm theo hướng dẫn chi tiết\ntrên màn hình để hoàn thành thủ tục nhập học/khám bệnh.\n")
#I/O
raw_patient_name = input("1. Vui lòng nhập Họ và Tên đầy đủ (Ví dụ: Nguyen Van A): ")
raw_patient_code = input("2. Nhập Mã bệnh nhân nếu có (Ví dụ: BN-2026, hoặc bấm Enter để bỏ qua): ")
raw_body_temperature = input("3. Nhập nhiệt độ cơ thể hiện tại (Ví dụ: 36.5, 37.2 - Không nhập chữ 'độ'): ")
raw_heart_rate = input("4. Nhập nhịp tim của bạn bằng số (Ví dụ: 75, 82 - Không nhập chữ 'nhip'): ")
raw_body_weight = input("5. Nhập cân nặng hiện tại của bạn (Ví dụ: 52.5, 65 - Không nhập chữ 'kg'): ")
raw_department_target = input("6. Nhập Khoa/Phòng muốn đến khám (Ví dụ: Khoa Noi, Phong Tai Mui Hong): ")

# Chuẩn hóa văn bản và ép kiểu ngầm bên dưới hệ thống sang kiểu dữ liệu đích
patient_name = raw_patient_name.strip().title()
patient_code = raw_patient_code.strip().upper() if raw_patient_code.strip() else "CHƯA CÓ"
department_target = raw_department_target.strip()
# Ép kiểu dữ liệu sinh hiệu sang Float và Integer để tính toán/lưu trữ 
body_temperature = float(raw_body_temperature)
heart_rate = int(raw_heart_rate)
body_weight = float(raw_body_weight)

#Print ra đẹp mắt
print("\n" + "#" * 55)
print(" " * 12 + "PHIẾU KHÁM BỆNH ĐIỆN TỬ TỔNG HỢP")
print("#" * 55)
print(f" Họ và tên bệnh nhân : {patient_name}")
print(f" Mã số định danh     : {patient_code}")
print(f" Khoa/Phòng chỉ định : {department_target}")
print("-" * 55)
print(" CHỈ SỐ SINH HIỆU LÂM SÀNG:")
print(f"  + Nhiệt độ cơ thể  : {body_temperature} °C")
print(f"  + Nhịp tim         : {heart_rate} lần/phút")
print(f"  + Cân nặng hiện tại: {body_weight} kg")
print("-" * 55)
print("Trạng thái: Đăng ký thành công! Vui lòng đến thẳng phòng khám.")
print("#" * 55)

# Lưu trữ hệ thống cho IT 
print("\n" + "[SYSTEM LOGS - FOR IT DEPARTMENT ONLY]")
print("=" * 55)
print(f"Biến: patient_name       | Kiểu dữ liệu chuẩn hóa: {type(patient_name)}")
print(f"Biến: patient_code       | Kiểu dữ liệu chuẩn hóa: {type(patient_code)}")
print(f"Biến: department_target  | Kiểu dữ liệu chuẩn hóa: {type(department_target)}")
print(f"Biến: body_temperature   | Kiểu dữ liệu chuẩn hóa: {type(body_temperature)}")
print(f"Biến: heart_rate         | Kiểu dữ liệu chuẩn hóa: {type(heart_rate)}")
print(f"Biến: body_weight        | Kiểu dữ liệu chuẩn hóa: {type(body_weight)}")
print("=" * 55)
print("Thông điệp log: Toàn bộ dữ liệu được chuẩn hóa thành công. Không có lỗi crash.")