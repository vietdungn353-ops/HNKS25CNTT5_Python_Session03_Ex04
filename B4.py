# Input: Nhập số lượng nhân sự mới
# Output: 
#   - Khi nhập số lượng âm hoặc bằng 0 phải in ra thông báo 
#   [LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn 
#   hơn 0.
#   - Khi nhập số lượng thích hợp. Đưa ra thông báo:
#   [THÀNH CÔNG] Đã ghi nhận yêu cầu phát tài sản cho số nhân 
#   sự mới.
#   Bảng giải pháp                      |Độ ngắn gọn          |Dễ đọc
#   1. Sử dụng vòng while cho từng yêu  |Ngắn gọn, dễ fix bug |Rất dễ đọc
#   cầu đầu vào thông tin và bắt người  |                     |
#   dùng nhập đến khi đúng thì thôi     |                     |
#   2. Sử dụng if else lồng cho từng    |Rất dễ rối khi có    |Khó đọc, dễ 
#   điều kiện người dùng nhập           |thêm rằng buộc       |khó nhìn ra lỗi
#
# Chốt: Sử dụng cách 2 -> Phần Ưu điểm quá rõ ràng khi so sánh 2 bảng

new_employees = int(input("Hãy nhập số lượng nhân sự mới: "))
while new_employees <= 0:
    print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
    new_employees = int(input("Hãy nhập số lượng nhân sự mới: "))
print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu phát tài sản cho {new_employees} nhân sự mới.")
print("---- CHƯƠNG TRÌNH KẾT THÚC ----")
