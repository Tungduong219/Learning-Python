from collections import Counter
def count_words(sentence:str)-> dict:
    if not isinstance(sentence,str):
        raise TypeError("Đầu vào phải là một chuỗi")
    return dict(Counter(sentence.lower().split()))
if __name__ == "__main__":
    print(count_words(""))
