import json
from pathlib import Path

DEFAULT_DATA_FILE = Path(__file__).resolve().parent / "data" / "students.json"


def validate_student(students):
    if not isinstance(students,dict):
        print("Dữ liệu đầu vào không phải một Dict! ")
        return False
    require_key = ("ma_sv","ten","lop","diem")
    for key in require_key:
        if key not in students:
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


def validate_students(students):
    if not isinstance(students,list):
        print("Dữ liệu đầu vào phải ở dạng list! ")
        return False
    if not students:
        print("Dữ liệu đầu vào rỗng! ")
    emty_set = set()
    for student in students:
        bool = validate_student(student)
        if bool == False:
            return False
        if student["ma_sv"] in emty_set:
            print("Mã sinh viên bị trùng lặp! ")
            return False
        else:
            emty_set.add(student["ma_sv"])
    return True

def load_students(file_path):
    try:
        with open (file_path,encoding = "utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print("File không tồn tại! ")
        return []
    except json.JSONDecodeError:
        print("File JSON không hợp lệ!")
        return None
    is_valid = validate_students(data)
    if is_valid == True:
        return data
    return None
    
    
def main():
    file_path = DEFAULT_DATA_FILE
    print(load_students(file_path))

if __name__ == "__main__":
    main()