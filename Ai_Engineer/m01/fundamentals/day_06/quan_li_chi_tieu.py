import json
import sys
from datetime import datetime
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "chi_tieu.json"
file_path = DATA_FILE
required_key = {"ten_khoan","so_tien", "danh_muc"}
rloai_khoan_chi = {"THU","CHI"}
def doc_du_lieu(file_path):
    try:
        with open(file_path, encoding = 'utf-8') as file:
            data = json.load(file)
        if not isinstance(data, list):
            print("Dữ liệu của bạn không hợp lệ! ")
            sys.exit()
        else:
            for item in data:
                if not isinstance(item,dict):
                    print("Danh sách nạp vào ở dạng không hợp lệ!")
                    sys.exit()
                for rq in required_key:
                    if rq not in item:
                        print("Có khoản chi tiêu bị thiếu dữ liệu!")
                        sys.exit()
                loai_khoan = item.get("loai_khoan","CHI")
                if not isinstance(loai_khoan, str):
                    print("Loại khoản không hợp lệ!")
                    sys.exit()
                else:
                    if loai_khoan not in rloai_khoan_chi:
                        print("Bạn có khoản chi không hợp lệ! ")
                        sys.exit()
                if isinstance(item["so_tien"],bool):
                    print("Số tiền ở dang bool không hợp lệ! ")
                    sys.exit()
                else:  
                    if not isinstance(item["so_tien"], int) or (item["so_tien"] < 0):
                        print("Có khoản chi có số tiền chưa phù hợp!")
                        sys.exit()
                if not isinstance(item["ten_khoan"],str) or not isinstance(item["danh_muc"],str):
                    print("Tên khoản, danh mục ở dạng không hợp lệ! ")
                    sys.exit()
                else:
                    ten = item["ten_khoan"].strip()
                    dmuc = item["danh_muc"].strip()
                    if not ten or not dmuc:
                        print("Tên khoản hoặc danh mục của bạn rỗng")
                        sys.exit()
                if "ngay" in item:
                    if not isinstance(item["ngay"],str):
                        print("Ngày không hợp lệ! ")
                        sys.exit()
                    else:
                        try:
                            ngay = item["ngay"]
                            ngay_chuan = datetime.strptime(ngay, "%Y-%m-%d")
                        except ValueError:
                            print("Ngày không ở dạng str hợp lệ!")
                            sys.exit()
                        else:
                            ngay_chuan = ngay_chuan.date().isoformat()
                            if ngay!= ngay_chuan:
                                print("Ngày trong file dữ liệu không ở dạng ngày chính xác!")
                                sys.exit()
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
    print(f"{'STT ':<5} | {'Tên khoản chi ':<15} | {'Số tiền ':<20} | {'Danh mục ':<10} | {"Loại khoản":<5} | {"Ngày":<10}")
    for stt, item in enumerate(data, start = 1):
        ten = item["ten_khoan"]
        tien = f"{item["so_tien"]:,} VND"
        danh_muc = item["danh_muc"]
        loai_khoan = item.get("loai_khoan","CHI")
        ngay = item.get("ngay","Chưa có ngày")
        print(f"{stt:<5} | {ten:<15} | {tien:<20} | {danh_muc:<10} | {loai_khoan:<10} | {ngay:<10}")

def nhap_khoan_chi():
    while True:
        temp = input("Nhập tên khoản chi: ")
        temp = temp.strip()
        if not temp:
            print("Bạn không được để trống tên khoản chi ")
            continue
        else: 
            ten_khoan = temp
            break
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
    while True:
        temp = input("Hãy nhập tên danh mục chi tiêu: ")
        temp = temp.strip()
        if not temp:
            print("Bạn không thể nhập tên danh mục rỗng! ")
            continue
        else:
            danh_muc = temp
            break
    while True:
        temp = input("Hãy nhập vào loại giao dịch: ")
        if (temp not in rloai_khoan_chi):
            print("Bạn phải nhập vào loại khoản là THU / CHI! ")
            continue
        else:
            loai_khoan = temp
            break
    while True:
        temp = input("Hãy nhập ngày giao dịch: ")
        try:
            ngay_chuan = datetime.strptime(temp, "%Y-%m-%d")
            ngay_chuan = ngay_chuan.date().isoformat()
        except ValueError:
            print("Bạn nhận sai định dạng ngày hãy nhập lại! ")
            continue
        else:
            break
    data = {
        "ten_khoan":ten_khoan,
        "so_tien":gia,
        "danh_muc":danh_muc,
        "loai_khoan":loai_khoan,
        "ngay":ngay_chuan}
    return data

def thong_ke_danh_muc(data):
    thong_ke = {}
    for item in data:
        loai_khoan = item.get("loai_khoan","CHI")
        if loai_khoan == "THU":
            continue
        else:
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

def tim_kiem_khoan_chi(data):
    while True:
        temp = input("Hãy nhập vào khoan chi muon tim kiem: ")
        temp = temp.strip().lower()
        if not temp:
            print("Bạn không thể nhập vào chuỗi rỗng! ")
            continue
        else:
            tim = temp
            ket_qua = []
            for item in data:
                ten = item["ten_khoan"].lower()
                if tim in ten:
                    ket_qua.append(item)
            if not ket_qua:
                print("Không tìm thấy tên khoản chi phù hợp")
            else:
                hien_thi_danh_sach(ket_qua)
            break
def bao_cao_dt(data):
    bao_cao = {
        "THU":0,
        "CHI":0
    }
    for item in data:
        loai = item.get("loai_khoan", "CHI")
        tien = item["so_tien"]
        if loai == "THU":
            bao_cao["THU"]+=tien
        else:
            bao_cao["CHI"]+=tien
    print(f"{'Loại danh mục':<7} | {'Giá tiền':<9}")
    for key, value in bao_cao.items():
        print(f"{key:<13} | {value:<9}")
    print(f"Chênh lệch: {(bao_cao["THU"]-bao_cao["CHI"])}")

def menu(file_path,data):
    while True:
        print("-"*50)
        print("Menu chi tiêu")
        print("-"*50)
        print("1. Xem toàn bộ danh sách chi tiêu")
        print("2. Thêm khoản chi tiêu mới")
        print("3. Thống kê tổng tiền theo từng danh mục")
        print("4. Tìm kiếm khoản chi theo tên")
        print("5. Báo cáo tổng hợp tài chính")
        print("6. Thoát chương trình")
        print("="*50)
        temp = input("Hãy chọn chức năng từ 1-6: ")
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
                tim_kiem_khoan_chi(data)
            elif (chon == 5):
                bao_cao_dt(data)
            elif (chon == 6):
                print("Hẹn gặp lại!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại! ")
                continue

def main():
    file_path = DATA_FILE
    data = doc_du_lieu(file_path)
    menu(file_path, data)

if __name__ == '__main__':
    main()



