from itertools import cycle


def distribute_tasks(tasks, workers):
    return list(zip(tasks,cycle(workers)))

def main():
    assert distribute_tasks(
        [1, 2, 3, 4, 5], ["A", "B"]
    ) == [
        (1, "A"),
        (2, "B"),
        (3, "A"),
        (4, "B"),
        (5, "A")
    ]

    assert distribute_tasks([], ["A", "B"]) == []

    assert distribute_tasks([1, 2], []) == []

    assert distribute_tasks(
        [1, 2, 3], ["A"]
    ) == [(1, "A"), (2, "A"), (3, "A")]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()