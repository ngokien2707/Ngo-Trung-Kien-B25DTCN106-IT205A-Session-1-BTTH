import random

full_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
yob = int(input("Nhập năm sinh: "))
phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
sign = input("Nhập triệu chứng: ")
cost = float(input("Nhập chi phí khám: "))

random_number = random.randint(100, 999)

patient_id = f"BN{yob}{random_number}"

print("\n---- THẺ BỆNH NHÂN ----")

print(f"Mã bệnh nhân: {patient_id} ({type(patient_id)})")
print(f"Tên bệnh nhân: {full_name}")
print(f"Giới tính: {gender}")
print(f"Năm sinh: {yob}")
print(f"Số điện thoại: {phone_number}")
print(f"Email: {email}")
print(f"Triệu chứng: {sign}")
print(f"Chi phí khám: {cost} VNĐ ({type(cost)})")