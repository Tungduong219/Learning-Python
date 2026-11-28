def validate_student(students):
    if not isinstance(students,dict):
        print("Dữ liệu đầu vào không phải một Dict! ")
        return False
    require_key = ("ma_sv","ten","lop","diem")
    for key in require_key:
        if key not in students.keys():
            print("Dữ liệu đầu vào không có đủ các key yêu cầu!")
            return False
    #Kiểm tra Mã sinh viên, tên và lớp phải là chuỗi.
    if not isinstance(students["ma_sv"],str) or not (students["ma_sv"].strip()):
        print("Mã sinh viên không ở dạng chuỗi hợp lệ hoặc rỗng! ")
        return False
    if not isinstance(students["ten"],str) or not (students["ten"].strip()):
        print("Tên không ở dạng chuỗi hợp lệ hoặc rỗng! ")
        return False
    if not isinstance(students["lop"],str) or not (students["lop"].strip()):
        print("Lớp không ở dạng chuỗi hợp lệ hoặc rỗng! ")
        return False
    if (not isinstance(students["diem"],int) and not isinstance (students["diem"],float)) or isinstance(students["diem"],bool):
        print("Điểm phải ở dạng int hoặc float hoặc không được ở dạng Bool ! ")
        return False
    if not (students["diem"] >= 0) or not (students["diem"] <= 10):
        print("Điểm phải thuộc khoản từ 0 đến 10! ")
        return False 
    return True
def main():
    students = {
        "ma_sv": "SV01",
        "ten": "Đỗ Tùng Dương",
        "lop": "A01",
        "diem": 10
    }
    print(validate_student(students))

if __name__ == "__main__":
    main()