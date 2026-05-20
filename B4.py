# input: 
#Biến           |Ý nghĩa          |Kiểu dữ liệu  
#age            |Tuổi bệnh nhân   |int
#blood_pressure |Huyết áp tâm thu |int
#blood_sugar    |Đường huyết      |int

#Output                     
#Trường hợp                 |Kết quả
# Thỏa mãn tất cả điều kiện |"ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# Sai ít nhất 1 điều kiện   |"TỪ CHỐI PHẪU THUẬT"
# Dữ liệu âm                |"Dữ liệu không hợp lệ"

# So sánh 2 giải pháp thực hiện
#Tiêu chí       |Flat Logic |Nested if
#Độ ngắn gọn    |Ngắn gọn   |Dài hơn
#Kiểm tra logic |Dễ đọc hơn |Dễ rỗi do nhiều thụt lề
#Thông báo lỗi  |Nhanh      |Chi tiết hơn

# Chốt: Giải pháp 2

age = int(input("Nhập tuổi:"))
if age < 0 or age > 75:
    print("TỪ CHỐI PHẪU THUẬT. Tuổi không hợp lệ!")
else:
    blood_pressure = int(input("Hãy nhập huyết áp: "))
    if blood_pressure < 90 or blood_pressure > 140:
        print("TỪ CHỖI PHẪU THUẬT. Giá trị huyết áp không hợp lệ!")
    else:
        blood_sugar = int(input("Hãy nhập đường huyết: "))
        if blood_sugar > 150 or blood_sugar < 0:
            print("TỪ CHỐI PHẪU THUẬT. Đường huyết không hợp lệ!")
        else:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")