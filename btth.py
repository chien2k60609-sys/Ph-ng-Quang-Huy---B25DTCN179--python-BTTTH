import random


patient_name = input("Nhập tên bệnh nhân (Ví dụ: Nguyen Van A): ")
gender = input("Nhập giới tính (Nam/Nữ): ")
year_of_birth = input("Nhập năm sinh (Ví dụ: 2005): ")
phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
medical_fee = input("Nhập chi phí khám (Ví dụ: 150000): ")


year_of_birth = int(year_of_birth)
medical_fee = float(medical_fee)


random_number = random.randint(100, 999)
patient_code = "BN" + str(year_of_birth) + str(random_number)


print("\n===================================")
print("        THẺ THÔNG TIN BỆNH NHÂN")
print("===================================")

print("Mã bệnh nhân:", patient_code)
print("Tên bệnh nhân:", patient_name)
print("Giới tính:", gender)
print("Năm sinh:", year_of_birth)
print("Số điện thoại:", phone_number)
print("Email:", email)
print("Triệu chứng:", symptom)
print("Chi phí khám:", medical_fee, "VND")
print("===================================")


print("\n========== KIỂM TRA DỮ LIỆU ==========")
print("patient_name =", type(patient_name))
print("gender =", type(gender))
print("year_of_birth =", type(year_of_birth))
print("phone_number =", type(phone_number))
print("email =", type(email))
print("symptom =", type(symptom))
print("medical_fee =", type(medical_fee))
print("======================================")