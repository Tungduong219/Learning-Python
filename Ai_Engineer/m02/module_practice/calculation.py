from .validation import validate_order


def calculate_total(price, quantity):
    result = validate_order(price, quantity)
    if not result:
        print("Dữ liệu không hợp lệ! ")
        return None
    return price * quantity

def main():
    price = int(input("Hãy nhập vào giá tiền: "))
    quantity = int(input("Hãy nhập vào số lượng: "))
    print(calculate_total(price,quantity))
if __name__ == "__main__":
    main()
