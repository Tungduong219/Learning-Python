from Ai_Engineer.m01.practice.inventory_manager import (
    export_stock,
    inventory_manager,
    inventory_summary,
)
from Ai_Engineer.m01.practice.inventory_manager.import_stock import import_stock


def menu(products):
    print("="*25)
    print("     QUẢN LÝ KHO HÀNG     ")
    print("=" *25)
    print("1. Xem danh sách sản phẩm")
    print("2. Tìm kiếm sản phẩm")
    print("3. Nhập kho")
    print("4. Xuất kho")
    print("5. Thống kê kho hàng")
    print("6. Thoát chương trình")
    print("="*25)
    while True:
        temp  = input("Hãy nhập lựa chọn của bạn: ")
        try:
            temp = int(temp)
        except ValueError:
            print("Bạn nhập giá trị không hợp lệ! ")
            continue
        else:
            chon = temp
            if (chon == 1): 
                print(products)
            elif (chon==2):
                product_id = input("Hãy nhập mã sản phẩm bạn muốn tìm kiếm: ") 
                print(inventory_manager.find_product(products,product_id))
            elif (chon ==3):
                product_id = input("Hãy nhập mã sản phẩm cần cập nhật: ")
                while True:
                    temp = input("Nhập số lượng muốn thêm: ")
                    try:
                        temp = int(temp)
                    except ValueError:
                        print("Bạn phải nhập vào một số nguyên dương! ")
                        continue
                    quantity = temp
                    break
                print(import_stock(products,product_id,quantity))
                print(products)
            elif (chon == 4):
                product_id = input("Hãy nhập sản phẩm muốn xuất kho: ")
                while True:
                    temp = input("Nhập số lượng muốn thêm: ")
                    try:
                        temp = int(temp)
                    except ValueError:
                        print("Bạn phải nhập vào một số nguyên dương! ")
                        continue
                    quantity = temp
                    break
                print(export_stock.export_stock(products,product_id,quantity))
                print(products)
            elif (chon == 5):
                result = inventory_summary.inventory_summary(products)
                for key, value in result.items():
                    print(f"{key}:{value}")
            elif (chon == 6):
                break
            else:
                print("Lựa chọn của bạn không hợp lệ! ")
                continue
def main():
    products = [
        {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
        {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
        {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 15}
    ]
    menu(products)

if __name__ == "__main__":
    main()