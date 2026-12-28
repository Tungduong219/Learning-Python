from abc import ABC, abstractmethod


class AIModel(ABC):
    total_models = 0
    def __init__(self, name):
        self.validate_name(name)
        self.__name = name
        AIModel.total_models +=1

    @property
    def name(self):
        return self.__name


    @staticmethod
    def validate_name(name):
        if not isinstance(name, str):
            raise TypeError("Tên model phải là chuỗi! ")
        if not name.strip():
            raise ValueError("Tên model rỗng! ")
        
    @classmethod
    def get_total_models(cls):
        return cls.total_models

    def get_info(self):
        return (f"Tên model: {self.name}")

    def __str__(self):
        return self.get_info()

    @abstractmethod
    def predict(self, data):
        result = []
        return result

    def __call__(self, data):
        return self.predict(data)

class ThresholdModel(AIModel):
    def __init__(self, name, threshold):
        self.threshold = threshold
        super().__init__(name)

    @property
    def threshold(self):
        return self.__threshold

    @threshold.setter
    def threshold(self, threshold):
        self.validate_threshold(threshold)
        self.__threshold = threshold 

    @staticmethod
    def validate_threshold(threshold):
        if isinstance(threshold, bool):
            raise TypeError("Dữ liệu không được ở dạng Bool!")
        if not isinstance(threshold, (int,float)):
            raise TypeError("Sai kiểu dữ liệu đầu vào!")
        if 0 <= threshold <= 1:
            return True
        raise ValueError("Giá trị của threshold khôgn hợp lệ! ")

    def predict(self,data):
        result = []
        for i in data:
            if i >= self.threshold:
                result.append(1)
            else:
                result.append(0)
        return result

    def get_info(self):
        return super().get_info() + f"- Threshold: {self.threshold}"

    def __repr__(self):
        return f"{self.__class__.__name__}(name = {self.name!r}, Threshold = {self.threshold!r}) "

    def __eq__(self, other):
        if not isinstance(other, ThresholdModel):
            return NotImplemented
        return self.name == other.name and self.threshold == other.threshold

    def __lt__(self, other):
        if not isinstance(other, ThresholdModel):
            return NotImplemented
        return self.threshold < other.threshold

    # def __gt__(self, other):
    #     if not isinstance(other, ThresholdModel):
    #         return NotImplemented
    #     return self.threshold > other.threshold

class ConstantModel(AIModel):
    def __init__(self,name, label):
        self.label = label
        super().__init__(name)
    
    @property
    def label(self):
        return self.__label

    @label.setter
    def label(self, label):
        self.validate_label(label)
        self.__label = label

    @staticmethod
    def validate_label(label):
        if not isinstance(label,int):
            raise TypeError("Giá trị label không hợp lệ!")
        if isinstance (label, bool):
            raise TypeError("Giá trị label không hợp lệ!")
        if label not in (0,1):
            raise ValueError("Label chỉ nhận giá trị 0 và 1!")
        return True

    def predict(self,data):
        result = []
        for i in range(len(data)):
            result.append(self.label)
        return result

    def get_info(self):
        return super().get_info() + f"- Label: {self.label}"

    def __repr__(self):
            return f"{self.__class__.__name__}(name = {self.name!r}, " f"Label = {self.label!r})"

class Metric(ABC):
    @staticmethod
    def validate_inputs(expected, predicted):
        if not isinstance(expected, list):
            raise TypeError("Dữ liệu đầu vào phải là List! ")
        if not isinstance(predicted, list):
            raise TypeError("Dữ liệu đầu vào phải là List! ")
        if not expected or not predicted:
            raise ValueError("Danh sách rỗng! ")
        if len(expected) != len(predicted):
            raise ValueError("Độ dài 2 chuỗi không bằng nhau! ")
        for i in range (len(expected)):
            if not isinstance(expected[i], int):
                raise TypeError("Phần tử của mảng phải ở dạng số nguyên!")
            if not isinstance(predicted[i], int):
                raise TypeError("Phần tử của mảng phải ở dạng số nguyên!")
            if expected[i] not in [0,1]:
                raise ValueError("Phần tử trong danh sách phải trong khoảng [0;1]")
            if predicted[i] not in [0,1]:
                raise ValueError("Phần tử trong danh sách phải trong khoảng [0;1]")
            if isinstance(expected[i], bool):
                raise TypeError("Dữ liệu đầu vào không được ở dạng Bool!")
            if isinstance(predicted[i], bool):
                raise TypeError("Dữ liệu đầu vào không được ở dạng Bool")
        return True

    @abstractmethod
    def evaluate(self, expected, predicted) -> int | float| None:
        self.validate_inputs(expected, predicted)

class CorrectCountMetric(Metric):
    def evaluate(self, expected, predicted):
        super().evaluate(expected, predicted)
        result = 0
        for i in range(len(expected)):
            if expected[i] == predicted[i]:
                result+=1
        return result

class AccuracyMetric(Metric):
    def __init__(self, counter):
        self.__counter = counter

    def evaluate(self,expected, predicted):
        count = self.__counter.evaluate(expected, predicted)
        return count / len(expected)

class EvaluationPipeline:
    def __init__(self, model, metric):
        self.validate_model(model,metric)
        self.__model = model
        self.__metric = metric
        

    @staticmethod
    def validate_model(model, metric):
        if not isinstance(model, AIModel):
            raise TypeError("model truyền vào không phải đối tượng hợp lệ! ")
        if not isinstance(metric, Metric):
            raise TypeError("metric truyền vào không phải đối tượng hợp lệ! ")

    @property
    def model(self):
        return self.__model

    @property
    def metric(self):
        return self.__metric

    def run(self,data, expected):
        predict_list = self.__model.predict(data)
        result = self.__metric.evaluate(expected,predict_list)
        return {'model': self.__model.name, 'predictions':predict_list, 'score':result}

class ModelManager:
    def __init__(self):
        self.__models = []

    def add_model(self, model):
        if not isinstance (model, AIModel):
            raise TypeError("Model truyền vào phải là đối tượng AIModel!")
        for m in self.__models:
            if m.name == model.name:
                raise ValueError("Tên model đã tồn tại !")
        self.__models.append(model)
        return True


    @property
    def model_count(self):
        return len(self.__models)

    def __len__(self):
        return self.model_count

    def find_model(self, name):
        for m in self.__models:
            if m.name == name:
                return m
        return None

    def remove_model(self,name):
        result = self.find_model(name)
        if result is None:
            return False
        self.__models.remove(result)
        return True

    def get_all_info(self):
        return [m.get_info() for m in self.__models ]

    def evaluate_all(self, data, expected, metric):
        results = []
        for m in self.__models:
            pipeline = EvaluationPipeline(m,metric)
            results.append(pipeline.run(data, expected))
        return results
        
    def get_best_model(self, data, expected, metric):
        result = self.evaluate_all(data,expected, metric)
        if not result:
            return None
        best_model = max(result, key = lambda r :r["score"] )
        return best_model

    def __getitem__(self, index):
        print(f"Đang truy cập index:{index}")
        return self.__models[index]

    def __contains__(self, name):
        return self.find_model(name) is not None
        


def main():
    # manager = ModelManager()

    # model1 = ThresholdModel("Threshold AI", 0.5)
    # model2 = ConstantModel("Constant AI", 1)
    # model3 = ThresholdModel("Threshold AI", 0.8)

    # print(manager.model_count)

    # print(manager.add_model(model1))
    # print(manager.add_model(model2))

    # print(manager.model_count)

    # try:
    #     manager.add_model(model3)
    # except ValueError as e:
    #     print(e)

    # try:
    #     manager.add_model("ChatGPT")
    # except TypeError as e:
    #     print(e)

    # print(manager.model_count)

    # manager = ModelManager()

    # model1 = ThresholdModel("Model A", 0.5)
    # model2 = ConstantModel("Model B", 1)

    # manager.add_model(model1)
    # manager.add_model(model2)

    # print(manager.find_model("Model A") is model1)
    # print(manager.find_model("Model C"))

    # print(manager.remove_model("Model A"))
    # print(manager.model_count)

    # print(manager.remove_model("Model C"))
    # print(manager.model_count)
    # manager = ModelManager()

    # print(manager.get_all_info())

    # model1 = ThresholdModel("Model A", 0.5)
    # model2 = ConstantModel("Model B", 1)

    # manager.add_model(model1)
    # manager.add_model(model2)

    # print(manager.get_all_info())
    # model = ThresholdModel("Spam Detector", 0.5)

    # print(model.name)
    # print(model.get_info())
    # print(model)
    # print(type(model))

    # for info in manager.get_all_info():
    #     print(info)

    # model1 = ThresholdModel("Spam Detector", 0.5)
    # model2 = ConstantModel("Constant AI", 1)

    # print(model1)
    # print(model2)

    # # assert str(model1) == model1.get_info()

    # model1 = ThresholdModel("Spam Detector", 0.5)
    # model2 = ConstantModel("Constant AI", 1)

    # # print(model1)
    # # print(str(model1))
    # # print(repr(model1))

    # # models = [model1, model2]

    # # print(models)
    # print(repr(model1))
    # # ThresholdModel(name='Spam Detector', threshold=0.5)

    # print(repr(model2))
    # # ConstantModel(name='Constant AI', label=1)
    # manager = ModelManager()

    # print(len(manager))

    # manager.add_model(ThresholdModel("Model A", 0.5))
    # manager.add_model(ConstantModel("Model B", 1))

    # print(len(manager))
    # print(manager.model_count)

    # manager.remove_model("Model A")

    # print(len(manager))

    # assert len(manager) == manager.model_count
    # model1 = ThresholdModel("Spam Detector", 0.5)
    # model2 = ThresholdModel("Spam Detector", 0.5)
    # model3 = model1

    # print(model1 == model2)
    # print(model1 is model2)

    # print(model1 == model3)
    # print(model1 is model3)

    # print(id(model1))
    # print(id(model2))
    # print(id(model3))
    # model1 = ThresholdModel("AI A", 0.5)
    # model2 = ThresholdModel("AI B", 0.8)
    # model3 = ThresholdModel("AI C", 0.2)

    # print(model1 < model2)
    # print(model1 > model3)
    # print(model2 < model3)

    # models = [model1, model2, model3]

    # print(max(models).name)
    # print(min(models).name)

    # sorted_models = sorted(models)

    # for model in sorted_models:
    #     print(model.name, model.threshold)

    # print(model1 < model2)
    # print(model1 > model2)

    # models = [model1, model2, model3]

    # print(max(models).name)
    # print(min(models).name)

    # for model in sorted(models):
    #     print(model.name, model.threshold)
    # model1 = ThresholdModel("AI A", 0.5)
    # model2 = ConstantModel("AI B", 1)
    # model3 = ThresholdModel()

    # data = [0.2, 0.8, 0.6, 0.1]

    # print(model1(data))
    # print(model2(data))

    # print(callable(model1))
    # print(callable(model2))

    # assert model1(data) == model1.predict(data)
    # assert model2(data) == model2.predict(data)
    manager = ModelManager()

    manager.add_model(ThresholdModel("AI A", 0.5))
    manager.add_model(ConstantModel("AI B", 1))
    manager.add_model(ThresholdModel("AI C", 0.8))

    # for model in manager:
    #     print(model)

    # print("Kiểm thử thành công!")

    # iterator = iter(manager)
    # print(type(manager))
    # print(type(iterator))

    # print(next(iterator))
    # print(next(iterator))
    # print(next(iterator))

    # try:
    #     print(next(iterator))
    # except StopIteration:
    #     print("Đã duyệt hết model! ")
    # it1 = iter(manager)
    # it2 = it1

    # print(it1 is it2)

    # print(next(it1))
    # print(next(it1))

    # print(next(it2))

    # print(next(it1))
    # print(next(it2))

    manager = ModelManager()

    manager.add_model(ThresholdModel("AI A", 0.5))
    manager.add_model(ThresholdModel("AI B", 1))
    manager.add_model(ThresholdModel("AI C", 0.8))

    it = iter(manager)
    while True:
        model = next(it,None)
        if model is None:
            print("Iterater đã cạn kiệt! ")
            break
        print(model)


if __name__ == "__main__":
    main()