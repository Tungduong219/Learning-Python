class Counter:
    def __init__(self,limit):
        self.current = 1
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.limit:
            raise StopIteration

        value = self.current
        self.current +=1
        return value


class CountdownIterator:
    def __init__(self, start):
        self.validate_start_value(start)
        self.__start = start
        self.current = start

    @property
    def start(self):
        return self.__start
    
    @staticmethod
    def validate_start_value(start):
        if not isinstance(start, int):
            raise TypeError("Sai kiểu dữ liệu! ")
        if isinstance(start, bool):
            raise TypeError("Giá trị Start không được ở kiểu Bool!")
        if start < 0:
            raise ValueError("Giá trị không được âm!")

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -=1
        return value

class Countdown:
    def __init__(self, start):
        CountdownIterator.validate_start_value(start)
        self.__start = start

    @property
    def start(self):
        return self.__start

    def __iter__(self):
        return CountdownIterator(self.start)


def main():
    # counter = Counter(5)

    # print(counter.__dict__)
    # print(iter(counter) is counter)

    # print(next(counter))
    # print(counter.__dict__)

    # print(next(counter))
    # print(counter.__dict__)

    # print("Bắt đầu vòng lặp! ")

    # for x in counter:
    #     print(x)

    # print(counter.__dict__)

    # print(next(counter, "Đã hết dữ liệu!"))

    # countdown = CountdownIterator(5)

    # print(iter(countdown) is countdown)

    # print(next(countdown))
    # print(next(countdown))

    # for number in countdown:
    #     print(number)

    # print(next(countdown, "Hết dữ liệu!"))

    # print(list(countdown))

    # countdown2 = CountdownIterator(3)
    # print(list(countdown2))

    # print(list(CountdownIterator(0)))

    # try:
    #     CountdownIterator(-5)
    # except ValueError:
    #     print("Không chấp nhận số âm!")

    # try:
    #     CountdownIterator(True)
    # except TypeError:
    #     print("Không chấp nhận bool!")
    # countdown = Countdown(5)

    # # Test 1: Duyệt nhiều lần
    # print(list(countdown))
    # print(list(countdown))

    # # Test 2: Tạo hai Iterator
    # it1 = iter(countdown)
    # it2 = iter(countdown)

    # print(it1 is it2)
    # print(it1 is countdown)

    # # Test 3: Trạng thái độc lập
    # print(next(it1))
    # print(next(it1))
    # print(next(it2))

    # # Test 4: Duyệt phần còn lại
    # print(list(it1))
    # print(list(it2))

    # # Test 5: Duyệt lại Iterable
    # print(list(countdown))
    countdown = Countdown(5)

    it1 = iter(countdown)
    it2 = iter(countdown)

    print(it1 is it2)

    print(next(it1))
    print(next(it1))
    print(next(it2))

    print(list(countdown))
    print(list(countdown))

    try:
        Countdown(-5)
    except ValueError:
        print("Khởi tạo thất bại!")

if __name__ == "__main__":
    main()