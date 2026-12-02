def build_product_index(products):
    result = {product["ma_sp"]:product["ten"] for product in products}
    return result
def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000}]
    print(build_product_index(products))

if __name__ == "__main__":
    main()