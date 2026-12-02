def trang_thai(ton_kho):
    result = "Còn hàng" if ton_kho > 0 else "Hết hàng"
    return result
def build_inventory_details(products):
    result = {product["ma_sp"]:{"ten":product["ten"], "gia_tri_ton_kho":product["gia"] * product["so_luong"], "trang_thai":trang_thai(product["so_luong"])} for product in products}
    return result

def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 0}]
    print(build_inventory_details(products))

if __name__ == "__main__":
    main()