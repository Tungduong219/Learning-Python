def clean_names(names):
    list_name = [one_name.split() for one_name in names]
    name = [" ".join(one_name) for one_name in list_name]
    result = [name.title() for name in name if name]
    return result

def main():
    names = [
    "  ngUYỄn   văn an  ",
    "",
    "TRẦN THỊ BÌNH",
    "   ",
    "lÊ   hoàng nam",
    " đỖ tÙNG dƯƠNG "
    ]
    result = clean_names(names)
    print(result, end = ",\n")

if __name__ =="__main__":
    main()