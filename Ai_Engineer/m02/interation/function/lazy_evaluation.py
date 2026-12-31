def clean_text(text):
    text = text.lower()
    text = " ".join(text.split())
    return text

def is_valid_text(text):
    return len(text.replace(" ", "")) >= 3

def preprocess_dataset(data):
    data = map(clean_text, data)
    data = filter(is_valid_text, data)
    return data

def main():
    data = [
        "   HELLO PYTHON   ",
        "",
        "   ",
        " MACHINE    LEARNING ",
        "AI",
        "   DEEP LEARNING   "
    ]

    result = preprocess_dataset(data)

    assert iter(result) is result

    assert next(result) == "hello python"
    assert next(result) == "machine learning"
    assert next(result) == "deep learning"

    assert list(result) == []

    assert list(preprocess_dataset([])) == []
    assert list(preprocess_dataset(["", " ", "AI"])) == []

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()

        