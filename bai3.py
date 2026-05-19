# Nhập thông tin bệnh nhân
patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))


if patient_name.strip() == "" or patient_age < 0 or patient_age > 150:
    print("lỗi: tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người !")

else:

    if patient_age < 6:
        classification = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

    elif patient_age >= 80:
        classification = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

    else:
        classification = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."


print("Họ tên:", patient_name)
print("Tuổi:", patient_age)
print("Kết quả:", classification)


