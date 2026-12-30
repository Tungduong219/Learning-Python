import sys


def main():
    for n in [10,1000,1000000]:
        numbers_list = [x for x in range(n)]
        numbers_generator = (x for x in range(n))

        print(f"Số phần tử: {n}")
        print(f"List: {sys.getsizeof(numbers_list)} bytes")
        print(f"Generator: {sys.getsizeof(numbers_generator)} bytes")
        print("-"*40)


if __name__ == "__main__":
    main()