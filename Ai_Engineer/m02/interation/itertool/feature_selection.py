from itertools import combinations


def select_features(features, k):
    return list(combinations(features, k))

def main():
    assert select_features(["A", "B", "C", "D"], 2) == [
        ("A", "B"),
        ("A", "C"),
        ("A", "D"),
        ("B", "C"),
        ("B", "D"),
        ("C", "D")
    ]

    assert select_features(["A", "B"], 3) == []
    assert select_features(["A", "B"], 0) == [()]
    assert select_features(["A", "B"], 2) == [("A", "B")]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()