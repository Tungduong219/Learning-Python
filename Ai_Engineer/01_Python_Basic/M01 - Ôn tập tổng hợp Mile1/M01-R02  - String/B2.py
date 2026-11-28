def word_frequency(text):
    dem = {}
    dau_cau = [",", "!","?",".",":",";"]
    if not text:
        return dem
    else:
        text_low = text.lower()
        for dau in dau_cau:
            text_low = text_low.replace(dau," ")
        text_sp = text_low.split()
        for chu in text_sp:
            if chu in dem:
                dem[chu]+=1
            else:
                dem[chu] = 1
    return dem

def main():
    text = "Python is fun. Python is powerful!"
    print(word_frequency(text))
    
if __name__ == "__main__":
    main()