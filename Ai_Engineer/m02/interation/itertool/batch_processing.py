from itertools import islice


def take_batch(iterator, size):
    return list(islice(iterator,size))



def main():
    source = iter(range(7))

    assert take_batch(source, 3) == [0, 1, 2]
    assert take_batch(source, 3) == [3, 4, 5]
    assert take_batch(source, 3) == [6]
    assert take_batch(source, 3) == []

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()