def second_larget_element(data):
    if not data:
        print("Chuỗi của bạn rỗng hoặc không hợp lệ!")
        return None
    else:
        max_value = data[0]
        second_max = None
        for i in range(len(data)):
            if data[i] > max_value:
                second_max = max_value
                max_value = data[i]
            if (max_value > data[i]) and (second_max is None or data[i] > second_max):
                second_max = data[i]  
    return second_max

def main():
    data = [2,1]
    print(second_larget_element(data))

if __name__ == "__main__":
    main()