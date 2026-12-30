import sys


def generate_fibonacci():
    a, b = 0,1
    while True:
        yield a
        a,b = b, a+b

def main():
    fib = generate_fibonacci()

    for _ in range(10):
        print(next(fib))

    assert next(fib) == 55
    assert next(fib) == 89
    assert next(fib) == 144

    print(f"{sys.getsizeof(fib)} bytes")

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()
