from Ai_Engineer.m01.practice.inventory_manager import inventory_manager


def export_stock(products, product_id, quantity):
    result = inventory_manager.find_product(products, product_id)
    if result == None:
        print("Không tìm thấy id sản phẩm!")
        return False
    if not isinstance(quantity, int) or (quantity<=0) or isinstance(quantity,bool):
        print("Số lượng sản phẩm nhập vào không hợp lệ! ")
        return False
    if result["so_luong"] < quantity:
        print("Số lượng không đủ để xuất kho")
        return False
    result["so_luong"] -= quantity
    print("Đã xuất kho thành công! ")
    return True


def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 15}
    ]
    product_id = input("Hãy nhập mã sản phẩm muốn xuất kho: ")
    while True:
        temp = input("Hãy nhập số lượng muốn xuất kho: ")
        try: temp = int(temp)
        except ValueError:
            print("Bạn phải nhập 1 số nguyên dương! ")
            continue
        quantity = temp
        break 
    export_stock(products, product_id,quantity)
    print(products)

if __name__ == "__main__":
    main()