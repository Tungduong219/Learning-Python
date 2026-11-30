def inventory_summary(products):
    total_products = len(products)
    out_of_stock = []
    total_quantity = 0
    total_value = 0
    for product in products:
        total_quantity +=product["so_luong"]
        total_value += product["gia"] * product["so_luong"]
        if product["so_luong"] == 0:
            out_of_stock.append(product["ma_sp"])
    result = {
        "total_products":total_products,
        "total_quantity":total_quantity,
        "total_value": total_value,
        "out_of_stock": out_of_stock
    }
    return result



def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 0}]
    result = inventory_summary(products)
    for key, value in result.items():
        print(f"{key} : {value}")
if __name__ == "__main__":
    main()