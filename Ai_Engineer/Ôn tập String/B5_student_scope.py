import sys


def avg_score(students):
    if not students:
        print("Danh sách truyền vào rỗng! ")
        return
    else:
        tong_diem = 0
        for student in students:
            tong_diem += student["diem"]
        avg_score = tong_diem / len(students)
    return avg_score

def max_score_student(students):
    if not students:
        print("Danh sách truyền vào rỗng! ")
        return []
    else:
        max_score = students[0]["diem"]
        max_student = []
        for student in students:
            max_score = max(max_score, student["diem"])
        for student in students:
            if student["diem"] == max_score:
                max_student.append(student)
    return max_student

def min_score_students(students):
    if not students:
        print("Danh sách truyền vào rỗng! ")
        return []
    else:
        min_score = students[0]["diem"]
        min_students = []
        for student in students:
            min_score = min(min_score,student["diem"])
        for student in students:
            if student["diem"] == min_score:
                min_students.append(student)
    return min_students

def sinh_vien_target(students):
    if not students:
        print("Danh sách truyền vào rỗng! ")
        return[]
    else:
        danh_sach = []
        for student in students:
            if student["diem"] >= 5:
                danh_sach.append(student)
    return danh_sach

def thong_ke_sinh_vien(students):
    if not students:
        print("Danh sách truyền vào rỗng! ")
        return (0,0)
    else:
        dat = 0
        khong_dat = 0
        for student in students:
            if student["diem"] >=5:
                dat+=1
            else:
                khong_dat+=1
    return dat,khong_dat
def main():
    students = [
    {"ten": "An", "diem": 8},
    {"ten": "Binh", "diem": 6},
    {"ten": "Nam", "diem": 9},
    {"ten": "Hoa", "diem": 4},
    {"ten": "Linh", "diem": 7}
    ]
    if not students:
        print("File của bạn rỗng!")
        sys.exit()
    else:
        print(f"Điểm trung bình của các học sinh: {avg_score(students)}")
        max_students = max_score_student(students)
        print("\nDanh sách học sinh có điểm cao nhất: ")
        for max_student in max_students:
            max_student_ten = max_student["ten"]
            max_student_score = max_student["diem"]
            print(f"Họ tên: {max_student_ten} - Điểm: {max_student_score}")
        min_students = min_score_students(students)
        print("\nDanh sách học sinh có điểm thấp nhất: ")
        for min_student in min_students:
            min_students_ten = min_student["ten"]
            min_student_score = min_student["diem"]
            print(f"Họ tên: {min_students_ten} - Điểm: {min_student_score}")
        target = sinh_vien_target(students)
        print("\nSinh viên có điểm đạt chỉ tiêu: ")
        for student in target:
            ten = student["ten"]
            diem = student["diem"]
            print(f"Tên: {ten} - Điểm: {diem}")
        dat, khong_dat = thong_ke_sinh_vien(students)
        print(f"Số sinh viên đạt:{dat}\nSố sinh viên không đạt: {khong_dat}")

if __name__ == "__main__":
    main()