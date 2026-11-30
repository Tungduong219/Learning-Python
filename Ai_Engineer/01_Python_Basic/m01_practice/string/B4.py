def most_frequent(data):
    if not data:
        print("List bạn nhập vào rỗng! ")
        return
    else:
        frequent = {}
        for i in data:
            if i in frequent:
                frequent[i]+=1
            else:
                frequent[i] = 1
        most_value = data[0]
        max_frequency = frequent[most_value]
        for key,value in frequent.items():
            if value > max_frequency:
                max_frequency = value
                most_value = key
    most = (most_value, max_frequency)
    return most

def main():
    data = [1,2,3,4,5,6,7,3,4,5,2,4]
    print(most_frequent(data))

if __name__ == "__main__":
    main()