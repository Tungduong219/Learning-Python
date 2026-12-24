class ThresholdModel:
    def __init__(self, threshold):
        self.threshold = threshold

    def predict(self, data):
        result = []
        for i in data:
            if i >= self.threshold:
                result.append(1)
            else:
                result.append(0)
        return result

class ConstantModel:
    def __init__(self, label):
        self.validate_label(label)
        self.label = label

    @staticmethod
    def validate_label(label):
        if isinstance(label, bool):
            raise TypeError("Label không được nhận giá trị Bool! ")
        if not isinstance(label, int):
            raise TypeError("Giá trị label phải ở dạng số nguyên! ")
        label_true = [0,1]
        if label not in label_true:
            raise ValueError("Label chỉ được nhận giá trị 0 hoặc 1! ")
        return True
    
    def predict(self,data):
        result = []
        for i in range(len(data)):
            result.append(self.label)
        return result

class CorrectCountMetric:
    def evaluate(self, expected, predicted):
        if len(expected) != len(predicted):
            raise ValueError("2 list không có cùng số lượng phần tử! ")
        if not expected and not predicted:
            raise ValueError("Danh sách rỗng!")
        count = 0
        for i in range(len(expected)):
            if expected[i] == predicted[i]:
                count +=1
        return count

class AccuracyMetric:
    def __init__(self):
        self.counter = CorrectCountMetric()
    
    def evaluate(self, expected, predicted):
        count = self.counter.evaluate(expected, predicted)
        return count / len(expected)

class EvaluationPipeline:
    def __init__(self, model, metric):
        self.model = model
        self.metric = metric

    def run(self, data, expected):
        du_doan = self.model.predict(data)
        result = self.metric.evaluate(expected, du_doan)
        return {'predictions':du_doan, 'score':result}
