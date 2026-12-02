def get_inventory_values(products):
    result = {product["ma_sp"]:product["gia"]*product["so_luong"] for product in products if product["so_luong"]>0}
    return result
def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 0},
    {"ma_sp": "SP04", "ten": "Màn hình", "gia": 3000000, "so_luong": 5}]
    print(get_inventory_values(products))
if __name__ == "__main__":
    main()