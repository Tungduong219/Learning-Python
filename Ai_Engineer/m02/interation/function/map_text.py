def clean_text(text):
    text = text.lower()
    text = " ".join(text.split())
    return text

def clean_dataset(data):
    result = map(clean_text, data)
    return result

def main():
    data = [
        "   HELLO   PYTHON ",
        " MACHINE   LEARNING ",
        " AI    ENGINEERING ",
        "    "
    ]

    result = clean_dataset(data)

    assert iter(result) is result
    assert next(result) == "hello python"
    assert next(result) == "machine learning"
    assert list(result) == ["ai engineering", ""]
    assert list(result) == []

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()