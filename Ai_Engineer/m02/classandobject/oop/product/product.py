class Product:
    def __init__(self, ma_sp, ten_sp, gia, so_luong):
        self.ma_sp = ma_sp
        self.ten_sp = ten_sp
        self.gia = gia
        self.so_luong = so_luong

    def get_inventory_value(self):
        return self.so_luong * self.gia

    def is_in_stock(self):
        return self.so_luong > 0


def main():
    product1 = Product("SP01", "Laptop", 15000000, 10)
    product2 = Product("SP02", "Chuột", 250000, 30)
    product3 = Product("SP03", "Bàn phím", 500000, 0)

    print(product1.ten_sp)
    print(product1.get_inventory_value())
    print(product1.is_in_stock())

    print(product2.get_inventory_value())
    print(product2.is_in_stock())

    print(product3.get_inventory_value())
    print(product3.is_in_stock())

if __name__ == "__main__":
    main()
    
    