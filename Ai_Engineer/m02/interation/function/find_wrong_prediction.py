def find_wrong_predictions(expected, predicted):
    wrong_index = [index for index, (e,p) in enumerate(zip(expected, predicted, strict = True)) if e != p]
    return wrong_index

def main():
    assert find_wrong_predictions(
        [1, 0, 1, 1, 0],
        [1, 1, 1, 0, 0]
    ) == [1, 3]

    assert find_wrong_predictions(
        [1, 0, 1],
        [1, 0, 1]
    ) == []

    assert find_wrong_predictions(
        [1, 0, 1],
        [0, 1, 0]
    ) == [0, 1, 2]

    assert find_wrong_predictions([], []) == []

    try:
        find_wrong_predictions([1, 0], [1])
    except ValueError:
        print("Kiểm tra độ dài thành công!")
    else:
        raise AssertionError("Chưa kiểm tra độ dài!")

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()
        