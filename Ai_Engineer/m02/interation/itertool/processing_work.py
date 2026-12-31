from itertools import permutations


def generate_orders(task, k = None):
    return list(permutations(task,k))

def main():
    assert generate_orders(["A", "B", "C"], 2) == [
        ("A", "B"), ("A", "C"),
        ("B", "A"), ("B", "C"),
        ("C", "A"), ("C", "B")
    ]

    assert generate_orders(["A", "B"]) == [
        ("A", "B"), ("B", "A")
    ]

    assert generate_orders(["A"], 2) == []

    assert generate_orders([]) == [()]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()