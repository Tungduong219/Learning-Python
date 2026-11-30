import copy

from Ai_Engineer.m01.practice.inventory_manager.export_stock import export_stock


def simulate_export(products, product_id,quantity):
    test_products = copy.deepcopy(products)
    result = export_stock(test_products, product_id,quantity)
    if not result:
        return None
    return test_products

def main():
    products = [
        {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
        {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30}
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
    print(simulate_export(products, product_id,quantity))
if __name__ == "__main__":
    main()