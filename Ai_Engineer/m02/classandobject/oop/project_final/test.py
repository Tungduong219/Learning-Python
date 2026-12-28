def main():
    numbers = [10, 20, 30, 40, 50]

    it = iter(numbers)

    print(next(it))
    print(next(it))

    print("Vòng lặp thứ nhất")

    for x in it:
        print(x)

    print("Vòng lặp thứ hai")

    for x in it:
        print(x)

    print("Vòng lặp thứ ba")

    for x in numbers:
        print(x)

    print("Kết thúc chương trình")


if __name__ == "__main__":
    main()