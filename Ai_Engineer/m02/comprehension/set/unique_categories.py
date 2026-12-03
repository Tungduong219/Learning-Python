def get_unique_categories(products):
    return {
        product["danh_muc"].strip().lower()
        for product in products
        if product["danh_muc"].strip()
    }

def main():
    products = [
    {"ten": "Laptop", "danh_muc": "  Điện tử  "},
    {"ten": "Chuột", "danh_muc": "ĐIỆN TỬ"},
    {"ten": "Bàn", "danh_muc": "Nội thất"},
    {"ten": "Ghế", "danh_muc": " nội thất "},
    {"ten": "Bút", "danh_muc": "Văn phòng phẩm"},
    {"ten": "Khác", "danh_muc": "   "}]
    print(get_unique_categories(products))
if __name__ == "__main__":
    main()