from itertools import islice


def generate_batches(data, batch_size):
    validate_batch_size(batch_size)
    source = iter(data)
    while True:
        batch = tuple(islice(source, batch_size))
        if not batch:
            return
        yield batch

def validate_batch_size(batch_size):
    if isinstance(batch_size, bool):
        raise TypeError("Dữ liệu đầu vào không được kiểu Bool! ")
    if not isinstance(batch_size, int):
        raise TypeError("Dữ liệu đầu vào phải dưới dạng Int!")
    if batch_size <= 0 :
        raise ValueError("Kích thước batch phải lớn hơn 0")

class DataLoader:
    def __init__(self, data, batch_size):
        self.validate_data(data)
        validate_batch_size(batch_size)
        self.__data = data
        self.__batch_size = batch_size

    @staticmethod
    def validate_data(data):
        if not isinstance(data,list) and not isinstance(data,tuple):
            raise TypeError("Dữ liệu đầu vào không hợp lệ!")

    @property
    def data(self):
        return self.__data

    @property
    def batch_size(self):
        return self.__batch_size

    def __iter__(self):
        return generate_batches(self.__data, self.__batch_size)

def predict_dataset(loader, model):
    for batch in loader:
        yield from model.predict(batch)

def evaluate_dataset(loader, model,expected):
    correct_count = 0
    total = 0

    predict = predict_dataset(loader, model)
    for e, p in zip(expected, predict, strict = True):
        total +=1
        if e == p:
            correct_count+=1
    if total == 0:
        raise ValueError
    accuracy = correct_count / total
    result =  {"correct_count": correct_count,
                "total": total,
                "accuracy":accuracy}
    return result
class ThresholdModel:
    def __init__(self, threshold):
        self.threshold = threshold
        self.calls = 0

    def predict(self, data):
        self.calls += 1
        return [1 if x >= self.threshold else 0 for x in data]
    
def main():
    loader = DataLoader([0.2, 0.8, 0.4, 0.9, 0.5], 2)
    model = ThresholdModel(0.5)

    expected = [0, 1, 1, 1, 1]

    result = evaluate_dataset(loader, model, expected)

    assert result == {
        "correct_count": 4,
        "total": 5,
        "accuracy": 0.8
    }

    assert model.calls == 3

    print("Kiểm thử thành công!")


if __name__ == "__main__":
    main()
