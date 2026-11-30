def is_palindrome(text):
    text = text.split()
    text = "".join(text).lower()
    if not text:
        return False
    else:
        mid = len(text) // 2
        step = 0
        while step < mid:
                if text[step] != text[len(text)-1-step]:
                    return False
                else:
                    step +=1
    return True       
    
def main():
    text = "a\tba"
    test = is_palindrome(text)
    print(test)

if __name__ =="__main__":
    main()