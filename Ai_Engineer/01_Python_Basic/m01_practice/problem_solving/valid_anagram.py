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
        else:
            emty_dict = {}
            for i in text1:
                if i in emty_dict:
                    emty_dict[i]+=1
                else:
                    emty_dict[i] = 1
            for i in text2:
                if i not in emty_dict:
                    return False
                else:
                    emty_dict[i] -= 1
                    if emty_dict[i] < 0:
                        return False
    return True

def main():
    text1 = "aba"
    text2 = "bba"
    print(valid_anagram(text1,text2))

if __name__ == "__main__":
    main()