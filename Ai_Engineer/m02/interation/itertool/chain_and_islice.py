from itertools import chain, islice


def merge_and_take(source, limit):
    return list(islice(chain.from_iterable(source),limit))

def main():
    assert merge_and_take(
        [[1, 2, 3], [4, 5, 6]], 4
    ) == [1, 2, 3, 4]

    assert merge_and_take(
        [[1, 2], [], (3, 4)], 10
    ) == [1, 2, 3, 4]

    assert merge_and_take([], 5) == []

    assert merge_and_take([[1, 2]], 0) == []

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()