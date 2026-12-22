class Product:
    @staticmethod
    def validate_price(price):
        if isinstance(price, bool):
            print("Giá không được ở dạng bool! ")
            return False
        if not isinstance(price, int):
            print("Giá phải ở dạng số nguyên! ")
            return False
        if price < 0:
            print("Giá không hợp lệ! ")
            return False
        return True
    
    @staticmethod
    def validate_quantity(quantity):
        if isinstance(quantity, bool):
            print("Số lượng sản phẩm không hợp lệ! ")
            return False
        if not isinstance(quantity, int):
            print("Số lượng không hợp lệ! ")
            return False
        if quantity<0:
            print("Số lượng phải lớn hớn 0")
            return False
        return True

    @classmethod
    def change_warehouse(cls,new_name):
        if not isinstance(new_name, str):
            print("Bạn phải nhập vào một chuỗi! ")
            return False
        new_name = new_name.strip().split()
        new_name = " ".join(new_name)
        if not new_name:
            print("Chuỗi không được trống hoặc chỉ toàn khoảng trắng")
            return False
        cls.warehouse_name = new_name
        print("Đã đổi thên thành công! ")
        return True
    
    @classmethod
    def get_total_products(cls):
        return cls.total_products
    
    warehouse_name = "Kho Hà Nội"
    total_products = 0

    def __init__(self, ma_sp, ten_sp, gia, so_luong):
        self.__ma_sp = ma_sp
        self.__ten = ten_sp
        self.gia = gia
        result = self.validate_quantity(so_luong)
        if result:
            self.__so_luong = so_luong
        else:
            raise ValueError("Không thể khởi tạo Constructor")
        Product.total_products +=1

    @property
    def inventory_value(self):
        return self.__so_luong * self.__gia
    @property
    def in_stock(self):
        return self.__so_luong > 0

    def import_stock(self, quantity):
        result = self.validate_quantity(quantity)
        if not result:
            return False
        if quantity == 0:
            print("Số lượng nhập phải lớn hơn 0")
            return False
        self.__so_luong+=quantity
        return True

    def export_stock(self, quantity):
        result = self.validate_quantity(quantity)
        if not result:
            print("Số lượng xuất kho không hợp lệ! ")
            return False
        if quantity <= 0:
            return False
        if quantity > self.so_luong :
            print("Không có đủ số lượng hàng để xuất kho")
            return False
        self.__so_luong -= quantity
        print("Đã cập nhật số lượng thành công! ")
        return True


    def get_info(self):
        return (f"{self.__ma_sp} - {self.__ten} - {self.__gia} - {self.__so_luong} - {self.warehouse_name}")
    
    @property
    def ma_sp(self):
        return self.__ma_sp

    @property
    def ten(self):
        return self.__ten

    @property
    def gia(self):
        return self.__gia
    
    @gia.setter
    def gia(self, new_price):
        result = self.validate_price(new_price)
        if result:
            self.__gia = new_price
        else:
            raise ValueError("Giá không hợp lệ! ")

    @property
    def so_luong(self):
        return self.__so_luong

    @property
    def stock_status(self):
        if self.__so_luong ==0:
            return "Hết hàng"
        if self.__so_luong <= 5:
            return "Sắp hết hàng"
        return "Còn hàng"


class ElectronicProduct(Product):
    def __init__(self,ma_sp,ten_sp,gia,so_luong, warranty_months):
        result = self.validate_warranty_month(warranty_months)
        if not result:
            raise ValueError("Hạn sử dụng không hợp lệ!")
        super().__init__(ma_sp,ten_sp, gia, so_luong)
        self.__warranty_months = warranty_months

    @property
    def warranty_months(self):
        return self.__warranty_months

    def get_info(self):
        return super().get_info()+(f" - Bảo hành:  {self.__warranty_months} tháng")
        

    def validate_warranty_month(self, warranty_month):
        if isinstance(warranty_month, bool):
            return False
        if not isinstance(warranty_month, int):
            return False
        return not warranty_month < 0

class FoodProduct(Product):
    def __init__(self, ma_sp, ten_sp, gia, so_luong, shelf_life_days):
        result = self.validate_shelf_life_days(shelf_life_days)
        if not result:
            raise ValueError("Không thể khởi tạo contructor")
        super().__init__(ma_sp, ten_sp, gia, so_luong)
        self.__shelf_life_days = shelf_life_days

    @property
    def shelf_life_days(self):
        return self.__shelf_life_days

    def get_info(self):
        return super().get_info()+(f" - Hạn sử dụng : {self.__shelf_life_days} ngày")

    def validate_shelf_life_days(self, shelf_life_days):
        if isinstance (shelf_life_days, bool):
            return False
        if not isinstance(shelf_life_days, int):
            return False
        return shelf_life_days > 0
        
class Inventory:
    def __init__(self):
        self.__products = []

    def add_product(self, product):
        if not isinstance(product, Product):
            return False
        for p in self.__products:
            if p.ma_sp == product.ma_sp:
                raise ValueError("Mã sản phẩm đã tồn tại")
        self.__products.append(product)
        return True

    def find_product(self,product_id):
        for p in self.__products:
            if p.ma_sp == product_id:
                return p
        return None

    @property
    def product_count(self):
        return len(self.__products)

    @property
    def total_inventory_value(self):
        return sum(p.so_luong * p.gia for p in self.__products)

    def get_all_info(self):
        return [p.get_info() for p in self.__products]

class InventoryReport:
    def __init__(self, inventory):
        self.__inventory = inventory

    def generate_report(self):
        so_loai = self.__inventory.product_count
        ton_kho = self.__inventory.total_inventory_value
        danh_sach = self.__inventory.get_all_info()
        danh_sach = "\n".join(danh_sach)
        return (f"BÁO CÁO TỒN KHO \nSố loại sản phẩm: {so_loai:<20} Tổng giá trị tồn kho: {ton_kho}\n{danh_sach}")


def main():
    # product1 = Product("SP01", "Laptop", 15000000, 10)
    # product2 = Product("SP02", "Chuột", 250000, 30)
    # product3 = Product("SP03", "Bàn phím", 500000, 0)

    # print(Product.total_products)
    # print(product1.get_info())

    # Product.warehouse_name = "Kho Lào Cai"

    # print(product1.warehouse_name)
    # print(product2.warehouse_name)

    # product1.warehouse_name = "Kho Hải Phòng"

    # print(product1.warehouse_name)
    # print(product2.warehouse_name)
    # print(Product.warehouse_name)

    print(Product.total_products)
    laptop = ElectronicProduct(
    "SP01", "Laptop", 15000000, 2, 24)

    print(laptop.ten)
    print(laptop.warranty_months)
    print(laptop.inventory_value)
    print(laptop.get_info())
    
    
    milk = FoodProduct("SP02", "Sữa", 20000, 10, 30)

    print(milk.shelf_life_days)
    print(milk.inventory_value)
    print(milk.get_info())

    inventory = Inventory()

    inventory.add_product(laptop)
    inventory.add_product(milk)

    report = InventoryReport(inventory)

    print(report.generate_report())

if __name__ == "__main__":
    main()