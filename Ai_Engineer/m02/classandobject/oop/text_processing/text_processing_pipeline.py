class TextCleaner:
    
    def clean(self, text):
        if not isinstance(text, str):
            raise TypeError("Bạn không nhập vào một chuỗi! ")
        text = text.split()
        text = " ".join(text)
        text = text.lower()
        return text

class UppercaseCleaner(TextCleaner):
    def clean(self, text):
        text = super().clean(text).upper()
        return text

class WordCounter:
    def count(self,text):
        if not isinstance(text, str):
            raise TypeError("Dữ liệu đầu vào phải ở dạng chuỗi")
        text = text.split()
        return len(text)

class TextPipeline:
    def __init__(self, cleaner, counter):
        self.cleaner = cleaner
        self.counter = counter

    def process(self, text):
        text = self.cleaner.clean(text)
        count = self.counter.count(text)
        return {'text':text,'word_count':count}

def main():
    cleaner = TextCleaner()
    uppercase_cleaner = UppercaseCleaner()
    counter = WordCounter()

    pipeline1 = TextPipeline(cleaner, counter)
    pipeline2 = TextPipeline(uppercase_cleaner, counter)

    text = "  Hello   Python World  "

    print(pipeline1.process(text))
    print(pipeline2.process(text))
    print(pipeline1.process(""))
    print(pipeline1.process("    "))

if __name__ == "__main__":
    main()