class Message:
    def __init__(self, message):
        result = self.validate_message(message)
        if not result:
            raise ValueError("Không thể khởi tạo contructor! ")
        self.__message = message

    @staticmethod
    def validate_message(message):
        return isinstance(message, str)

    def format(self):
        return self.__message

class BracketFormatter(Message):
    def format(self):
        return (f"[{super().format()}]")

class TagFormatter(Message):
    def format(self):
        return (f"<{super().format()}>") 

class CombinedFormatter(BracketFormatter, TagFormatter):
    def format(self):
        return super().format()

def main():
    msg = Message("Python")
    bracket = BracketFormatter("Python")
    tag = TagFormatter("Python")
    combined = CombinedFormatter("Python")

    print(msg.format())
    print(bracket.format())
    print(tag.format())
    print(combined.format())

if __name__ == "__main__":
    main()