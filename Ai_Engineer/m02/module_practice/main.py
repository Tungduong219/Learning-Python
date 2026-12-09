from .calculation import calculate_total


def main():
    while True:
        temp = input("Hãy nhập vào số tiền: ")
        try:
            temp = int(temp)
        except ValueError:
            print("Bạn phải nhập vào một số nguyên!")
            continue
        else: 
            price = temp
            break
    while True:
        temp = input("Hãy nhập vào số lượng : ")
        try:
            temp = int(temp)
        except ValueError:
            print("Bạn phải nhập vào một số nguyên! ")
            continue
        else: 
            quantity = temp
            break
    result = calculate_total(price, quantity)
    if result is None:
        print("Không tính toán thành công! ")
    else:
        print(f"Tổng tiền là: {result}")

if __name__ =="__main__":
    main()