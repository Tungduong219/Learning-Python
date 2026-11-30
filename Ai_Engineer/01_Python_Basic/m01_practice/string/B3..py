def remove_duplicates(data):
    emty_set = set()
    result = []
    for i in data:
        if i not in emty_set:
            emty_set.add(i)
            result.append(i)
    return result



def main():
    data = [3, 1, 2, 3, 1]
    print(remove_duplicates(data))
if __name__ == "__main__":
    main()