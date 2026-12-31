from itertools import count


def assign_ids(data, start = 100 , step =1):
    return list(zip(count(start, step),data))

def main():
    data = ["GPT", "Gemini", "Claude"]

    assert assign_ids(data, 100, 5) == [
        (100, "GPT"),
        (105, "Gemini"),
        (110, "Claude")
    ]

    assert assign_ids(["A", "B"]) == [
        (100, "A"),
        (101, "B")
    ]

    assert assign_ids([]) == []

    assert assign_ids(["A", "B"], 10, -2) == [
        (10, "A"),
        (8, "B")
    ]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()