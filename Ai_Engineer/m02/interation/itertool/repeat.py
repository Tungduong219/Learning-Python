from itertools import repeat


def assign_label(data,label):
    return list(zip(data, repeat(label)))

def main():
    assert assign_label(["A", "B", "C"], 1) == [
        ("A", 1),
        ("B", 1),
        ("C", 1)
    ]

    assert assign_label([], 0) == []

    assert assign_label([5, 6], 0) == [
        (5, 0),
        (6, 0)
    ]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()