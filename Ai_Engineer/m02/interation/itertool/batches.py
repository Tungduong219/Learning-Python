from itertools import batched


def create_batches(data, batch_size):
    return batched(data, batch_size)

def main():
    batches = create_batches(range(1, 8), 3)

    assert next(batches) == (1, 2, 3)
    assert next(batches) == (4, 5, 6)
    assert next(batches) == (7,)
    assert list(batches) == []

    assert list(create_batches([], 3)) == []

    source = iter(range(1, 7))
    batches = create_batches(source, 2)

    assert next(batches) == (1, 2)
    assert next(source) == 3
    assert list(batches) == [(4, 5), (6,)]

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()