from Ai_Engineer.m01.practice.inventory_manager import inventory_manager


def import_stock(products, product_id, quantity):
    result = inventory_manager.find_product(products,product_id)
    if result == None:
        print("Không tìm thấy sản phẩm cần cập nhật! ")
        return False
    if not isinstance(quantity,int) or (quantity <= 0) or isinstance(quantity, bool) :
        print("Số lượng nhập thêm không hợp lệ! ")
        return False
    result["so_luong"]+=quantity
    print("Đã cập nhật số lượng thành công! ")
    return True

def main():
    products = [
    {"ma_sp": "SP01", "ten": "Laptop", "gia": 15000000, "so_luong": 10},
    {"ma_sp": "SP02", "ten": "Chuột", "gia": 250000, "so_luong": 30},
    {"ma_sp": "SP03", "ten": "Bàn phím", "gia": 500000, "so_luong": 15}
    ]
    product_id = input("Hãy nhập vào mã product_id bạn cần cập nhật: ")
    quantity = int(input("Hãy nhập số lượng muốn thêm: "))
    print(import_stock(products, product_id,quantity))
    print(products)

if __name__ == '__main__':
    main()