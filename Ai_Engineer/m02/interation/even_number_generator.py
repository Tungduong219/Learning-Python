def generate_even_numbers(limit):
    return (i for i in range(0,limit+1, 2))

def main():
    numbers = generate_even_numbers(10)

    print(type(numbers))

    assert iter(numbers) is numbers
    assert next(numbers) == 0
    assert next(numbers) == 2
    assert list(numbers) == [4, 6, 8, 10]
    assert list(numbers) == []

    assert list(generate_even_numbers(7)) == [0, 2, 4, 6]
    assert list(generate_even_numbers(0)) == [0]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()
