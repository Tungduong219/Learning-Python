import json
from pathlib import Path

from Ai_Engineer.m01.practice.function_and_validation import student_list_validation

DEFAULT_DATA_FILE = Path(__file__).resolve().parent / "data" / "new_students.json"


def save_students(file_path, students):
    is_valid = student_list_validation.validate_students(students)
    if not is_valid:
        print("Dữ liệu sai chưa thể tiến hành ghi vào file! ")
        return False
    try:
        with open(file_path,mode = "w",encoding = "utf-8") as file_w:
            json.dump(students,file_w,ensure_ascii=False, indent = 4)
    except PermissionError:
        print("Không có quyền truy cập vào file! ")
        return False
    except FileNotFoundError:
        print("Thư mục cha không tồn tại! ")
        return False
    except IsADirectoryError:
        print("Lỗi đường dẫn trỏ đến thư mục! ")
        return False
    except OSError:
        print("Các lỗi hệ thống file khác! ")
        return False
    print("Ghi file thành công")
    return True
    
def main():
    file_path = DEFAULT_DATA_FILE
    students = [
        {"ma_sv": "SV01", "ten": "Đỗ Tùng Dương", "lop": "A01", "diem": 8.5},
        {"ma_sv": "SV02", "ten": "Nguyễn Văn An", "lop": "A02", "diem": 7},
        {"ma_sv": "SV03", "ten": "Trần Thị Bình", "lop": "A01", "diem": 9.5},
        {"ma_sv": "SV04", "ten": "Lê Hoàng Nam", "lop": "A03", "diem": 0},
        {"ma_sv": "SV05", "ten": "Phạm Thùy Linh", "lop": "A02", "diem": 10}
    ]
    save_students(file_path,students)

if __name__ == "__main__":
    main()