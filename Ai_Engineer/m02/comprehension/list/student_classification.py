def xep_hang(diem):
    result = "Giỏi" if diem>=8.5 else "Khá" if diem >= 7 else "Trung bình" if diem>=5 else "Không đạt" 
    return result
def classify_students(students):
    result = [f"{student["ten"]}: {xep_hang(student["diem"])}" for student in students]
    return result

def main():
    students = [
    {"ten": "An", "diem": 9},
    {"ten": "Binh", "diem": 7.5},
    {"ten": "Nam", "diem": 6},
    {"ten": "Hoa", "diem": 4},
    {"ten": "Linh", "diem": 8.5}
    ]
    result = classify_students(students)
    print(result, end  = ",\n")

if __name__ == "__main__":
    main()