def merge_sources(sources):
    for source in sources:
        yield from source

def main():
    sources = [
        ["image_01", "image_02"],
        ["image_03"],
        [],
        ["image_04", "image_05"]
    ]

    data = merge_sources(sources)

    assert next(data) == "image_01"
    assert next(data) == "image_02"

    assert list(data) == [
        "image_03",
        "image_04",
        "image_05"
    ]

    assert list(data) == []
    assert list(merge_sources([])) == []

    print("Kiểm thử thành công!")

    sources = [
    [1, 2],
    (3, 4),
    range(5, 8),
    (x for x in range(8, 10))
    ]

    assert list(merge_sources(sources)) == list(range(1, 10))

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()