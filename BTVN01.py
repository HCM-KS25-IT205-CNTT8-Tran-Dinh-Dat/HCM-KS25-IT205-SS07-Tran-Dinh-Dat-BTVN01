# Nhập dữ liệu ban đầu
student_name = "   ngUYEn vAn a   "
student_code = "   rk-001-python   "
email = "   Student01@GMAIL.com   "

# Chuẩn hóa dữ liệu
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

# In kết quả
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)