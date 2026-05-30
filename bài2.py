# Dictionary employee gồm những key như "employee_id", "full_name", "department", "status"
# dòng employee_id = employee[0] gây lỗi vì dictionary không truy cập bằng index, mà phải truy cập bằng key
# dictionary ko truy cập phần tử bằng index mà truy cập bằng key
# Dictionary không truy cập bằng index, mà phải truy cập bằng keyemployee_id = employee["employee_id"]
# dòng full_name = employee["name"] gây lỗi vì key "name" ko tồn tại
# Key đúng để lấy họ tên nhân viên là full_name
# dòng employee["employee_status"] = "official" chưa cập nhật trạng thái sinh viên vì Key "employee_status" không tồn tại. Key đúng là "status"
# để cập nhật trnagj thái sinh viên cần dùng key "status"
# dòng employee.append("base_salary", 15000000) gây lỗi vì Dictionary không có phương thức append()
# Dictionary  ko có phương thức appenr()
# Muốn thêm lương cơ bản base_salary bằng 15000000, cần viết lệnh employee["base_salary"] = 15000000
# dòng del employee["team"] gây lỗi vì Key "team" không tồn tại. Key đúng là "department"
# Muốn xóa thông tin phòng ban, cần dùng key "department"

# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]
employee["status"] = "official"
employee["base_salary"] = 15000000
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)
