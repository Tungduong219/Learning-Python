def get_available_product_names(products):
    in_stock = [product["ten"] for product in products if product["so_luong"] > 0]
    return in_stock

def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "so_luong": 0},
    {"ma_sp": "SP03", "ten": "Bàn phím", "so_luong": 15},
    {"ma_sp": "SP04", "ten": "Màn hình", "so_luong": 0}]
    print(get_available_product_names(products))

if __name__ == "__main__":
    main()