def get_stock_status(products):
    result = [f"{product["ten"]}: Còn hàng" if product["so_luong"]>0 else f"{product["ten"]}: Hết hàng" for product in products]
    return result
def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "so_luong": 0},
    {"ma_sp": "SP03", "ten": "Bàn phím", "so_luong": 15},
    {"ma_sp": "SP04", "ten": "Màn hình", "so_luong": 0}
    ]
    result = get_stock_status(products)
    for stock in result:
        print(stock,end = ",\n")

if __name__ == "__main__":
    main()