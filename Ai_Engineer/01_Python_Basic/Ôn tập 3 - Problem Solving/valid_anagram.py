def valid(text):
    emty_dict = {}
    for i in text:
        if i in emty_dict:
            emty_dict[i]+=1
        else:
            emty_dict[i] = 1
    return emty_dict

def valid_anagram(text1, text2):
    text1 = text1.lower().split()
    text1 = "".join(text1)
    text2 = text2.lower().split()
    text2 = "".join(text2)
    if not text1 or not text2:
        return False
    else:
        if len(text1) !=len(text2):
            return False
        dict1 = valid(text1)
        dict2 = valid(text2)
    return dict1 == dict2

def main():
    text1 = "abb"
    text2 = "bba"
    print(valid_anagram(text1,text2))

if __name__ == "__main__":
    main()