import json
import sys

file_path = 'chi_tieu.json'

def doc_du_lieu(file_path):
    try:
        with open(file_path, encoding = 'utf-8') as file:
            data = json.load(file)
        if isinstance(data, list):
            print("Dữ liệu trong file không ở dạng danh sách hợp lệ! ")
    except FileNotFoundError:
        print("File chưa tồn tại! ")
        data = []
    except json.JSONDecodeError:
        print("File ở trang thái không thực hiện được!")
        sys.exit()
    return data

def ghi_du_lieu(f_path, data):
    with open(f_path, 'w', encoding = 'utf-8') as f:
        json.dump(data, f , ensure_ascii= False , indent = 4)
        print("Đã lưu dữ liệu thành công")

def hien_thi_danh_sach(data):
    if not data:
        print("Danh sách chi tiêu đang trống! ")
        return
    print("\n"+"-"*50)
    print(f"{'STT ':<5} | {'Tên khoản chi ':<15} | {'Số tiền ':<11} | {'Danh mục ':<20}")
    for stt, item in enumerate(data, start = 1):
        ten = item["ten_khoan"]
        tien = f"{item["so_tien"]:,} VND"
        danh_muc = item["danh_muc"]
        print(f"{stt:<5} | {ten:<15} | {tien:<10} | {danh_muc:<20}")

def nhap_khoan_chi():
    ten_khoan = input("Nhập tên khoản chi: ")
    while True:
        temp = input("Hãy nhập số tiền cho khoản chi: ")
        try:
            temp = int(temp)
        except ValueError:
            print("Bạn phải nhập giá trị là số nguyên! ")
            continue
        else:
            if(temp < 0):
                print("Bạn phải nhập một số dương! ")
                continue
            else:
                gia = temp
                break
    danh_muc = input("Hãy nhập tên danh mục chi tiêu: ")
    data = {
        "ten_khoan":ten_khoan,
        "so_tien":gia,
        "danh_muc":danh_muc}
    return data

def thong_ke_danh_muc(data):
    thong_ke = {}
    for item in data:
        danh_muc = item["danh_muc"]
        tien = item["so_tien"]
        if danh_muc in thong_ke:
            thong_ke[danh_muc]+=tien
        else:
            thong_ke[danh_muc] = tien
    print("-"*50)
    print("Thống kê theo danh mục")
    print("-"*50)
    print(f"{'Danh mục':<10}|{'  Tổng tiền':<10}")
    for danh_muc,tien in thong_ke.items():
        print(f"{danh_muc:<10}|  {tien} VND")

def tim_kiem_khoan_chi(tim, data):
    tim = tim.strip().lower()
    ket_qua = []
    for item in data:
        ten = item["ten_khoan"].lower()
        if tim in ten:
            ket_qua.append(item)
    if not ket_qua:
        print("Không tìm thấy tên khoản chi phù hợp")
    else:
        hien_thi_danh_sach(ket_qua)

def menu(file_path,data):
    while True:
        print("-"*50)
        print("Menu chi tiêu")
        print("-"*50)
        print("1. Xem toàn bộ danh sách chi tiêu")
        print("2. Thêm khoản chi tiêu mới")
        print("3. Thống kê tổng tiền theo từng danh mục")
        print("4. Tìm kiếm khoản chi theo tên")
        print("5. Thoát chương trình")
        print("="*50)
        temp = input("Hãy chọn chức năng từ 1-5: ")
        try: 
            temp = int(temp)
        except ValueError:
            print("Chức năng bạn nhập phải là số nguyên!")
            continue
        else:
            chon = temp
            if (chon == 1): hien_thi_danh_sach(data)
            elif (chon == 2):
                data.append(nhap_khoan_chi())
                ghi_du_lieu(file_path,data)
            elif (chon == 3):
                thong_ke_danh_muc(data)
            elif (chon == 4):
                tim = input("Nhập từ khóa cần tìm kiếm: ")
                tim_kiem_khoan_chi(tim)
            elif (chon == 5):
                print("Hẹn gặp lại!")
                break

def main():
    file_path = 'chi_tieu.json'
    data = doc_du_lieu(file_path)
    menu(file_path, data)

if __name__ == '__main__':
    main()



