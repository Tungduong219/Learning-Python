from pathlib import Path

from Ai_Engineer.m01.practice.function_and_validation import (
    json_data_loading_and_validation,
    json_data_saving_and_validation,
    student_data_validation,
)

DEFAULT_DATA_FILE = Path(__file__).resolve().parent / "data" / "students.json"


def add_student(file_path, student):
    data = json_data_loading_and_validation.load_students(file_path)
    if data == None:
        print("Dữ liệu đọc từ file khôgn hợp lệ!")
        return False
    is_valid = student_data_validation.validate_student(student)
    if not is_valid:
        print("Dự liệu bạn muốn ghi vào file không hợp lệ!")
        return False
    for one_student in data:
        if student["ma_sv"] == one_student["ma_sv"]:
            print("Dữ liệu muốn thêm vào trùng mã sinh viên! ")
            return False
    data.append(student)
    is_valid = json_data_saving_and_validation.save_students(file_path,data)
    if is_valid == False:
        print("Không thể ghi học sinh với vào file!")
        return False
    return True
   
def main():
    file_path = DEFAULT_DATA_FILE
    student = {
    "ma_sv": "SV05",
    "ten": "Nam",
    "lop": "A01",
    "diem": 9}
    result = add_student(file_path,student)
    print(result)
if __name__ == "__main__":
    main()