def name_normalozation(name):
        name_sp = name.split()
        if not name_sp:
             print("Chuỗi nhập vào rỗng ! ")
             return
        else:
            name1 = " ".join(name_sp)
            name_up = name1.title()
            return name_up
def main():
    name = "  đỖ   tÙNG  dƯƠNG  "
    print(name_normalozation(name))
if __name__ == "__main__":
    main()