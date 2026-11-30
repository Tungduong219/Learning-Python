def data_grouping(students):
    if not students:
        return {}
    group = {}
    for student in students:
        lop = student["lop"]
        if lop not in group:
            group[lop] = []
        group[lop].append(student)
    return group


def main():
    students = {
        "A01": [{"ten": "An", "lop": "A01", "diem": 8}, {"ten": "Nam", "lop": "A01", "diem": 9}],
        "A02": [{"ten": "Binh", "lop": "A02", "diem": 6}, {"ten": "Linh", "lop": "A02", "diem": 7}],
        "A03": [{"ten": "Hoa", "lop": "A03", "diem": 4}],
    }

    student_list = [student for group in students.values() for student in group]
    print(data_grouping(student_list))


if __name__ == "__main__":
    main()