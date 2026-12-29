import inspect


def countdown(start):
    while start > 0:
        yield start
        start -= 1


def main():
    counter = countdown(3)

    print(inspect.getgeneratorlocals(counter))

    print(next(counter))
    print(inspect.getgeneratorlocals(counter))

    print(next(counter))
    print(inspect.getgeneratorlocals(counter))

    print(next(counter))
    print(inspect.getgeneratorlocals(counter))

    print(next(counter, None))
    print(inspect.getgeneratorlocals(counter))


if __name__ == "__main__":
    main()