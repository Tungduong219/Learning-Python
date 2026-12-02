
def generate_inventory_report(products):
    result = [{"ma_sp" : product["ma_sp"],
               "ten" : product["ten"],
               "gia_tri_ton_kho":product["gia"]*product["so_luong"]} for product in products if product["so_luong"]>0]
    return result
def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 0}]
    print (generate_inventory_report(products), end = ",")
if __name__ == "__main__":
    main()