#Input luôn là dữ liệu vào với kiểu str ta có (name, patient_id, department) đều là kiểu str nên khi nhập vào sẽ không có lỗi gì, nhưng khi in ra phiếu khám bệnh thì sẽ không có lỗi.
#Hệ thống hiển thị phiếu khám bệnh điện tử với định dạng rõ ràng

#giải pháp,hướng xủ lý :
#Chương trình thực hiện theo các bước:
#Hiển thị tiêu đề hệ thống
#Nhập thông tin bệnh nhân bằng input()
#Lưu dữ liệu vào các biến
#In lại thông tin dưới dạng phiếu khám
#Hiển thị thông báo hoàn tất
print("====Hệ thông tiếp nhận bệnh nhân====")
name = input("Nhập tên bệnh nhân: ")
patient_id = input("Nhập mã bệnh nhân: ")
department = input("Nhập khoa / phòng khám chỉ định: ")

print("=====Phiếu khám bệnh điện tử=====")
print("Tên bệnh nhân: ", name)
print("Mã bệnh nhân: ", patient_id)
print("Khoa / phòng khám chỉ định: ", department)
