print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên của bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

# trường nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("Cảnh Báo - Kiểu dữ liệu đang lưu là : ", type(weight))

# tại vì chưa gán kiểu dữ liệu float cho weight nên nhận định là str chuỗi kí tự 
# nên ta thêm vào khi khai báo thêm float vào biến là xong 