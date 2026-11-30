def find_product(products, product_id):
    if not products:
        return None
    for product in products:
        if product_id == product["ma_sp"]:
            return product
    return None

def main():
    products = [
        {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
        {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
        {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 15}
    ]
    product_id = input("Hãy nhập mã sản phẩm cần tìm: ")
    print(find_product(products,product_id))

if __name__ == "__main__":
    main()