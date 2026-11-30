def two_sum(data,target):
    emty_dict = {}
    for i in range(len(data)):
        key = target - data[i]
        if key in emty_dict:
            id1 = emty_dict[key]
            id2 = i
            return (id1,id2)
        emty_dict[data[i]] = i
    return None


def main():
    data=[3,3]
    target = 6
    print(two_sum(data,target))

if __name__ == "__main__":
    main()