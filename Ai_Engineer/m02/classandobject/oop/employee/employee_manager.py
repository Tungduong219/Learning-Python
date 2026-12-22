class Employee:
    total_employee = 0
    def __init__(self, employee_id, name, base_salary):
        self.__employee_id = employee_id
        self.__name = name
        self.base_salary = base_salary
        Employee.total_employee+=1

    @staticmethod
    def validate_salary(salary):
        if isinstance(salary, bool):
            return False
        if not isinstance (salary, int):
            return False
        return salary >= 0
    
    def calculate_salary(self):
        return self.__base_salary

    def get_info(self):
        return (f"ID: {self.__employee_id} - Tên: {self.__name} - LCB: {self.__base_salary}")

    @classmethod
    def get_total_employees(cls):
        return cls.total_employee

    @property
    def employee_id(self):
        return self.__employee_id

    @property
    def name(self):
        return self.__name

    @property
    def base_salary(self):
        return self.__base_salary

    @base_salary.setter
    def base_salary(self, base_salary):
        result = self.validate_salary(base_salary)
        if not result:
            raise ValueError("Lương cơ bản không hợp lệ! ")
        self.__base_salary = base_salary
class Developer(Employee):
    def __init__(self, employee_id, name, base_salary, overtime_hours):
        result = self.validate_overtime_hours(overtime_hours)
        if not result:
            raise ValueError("Giờ làm thêm không hợp lệ, không thể khởi tạo contructor! ")
        super().__init__(employee_id, name, base_salary)
        self.__overtime_hours = overtime_hours

    @staticmethod
    def validate_overtime_hours(overtime_hours):
        if isinstance(overtime_hours, bool):
            return False
        if not isinstance(overtime_hours, int):
            return False
        return overtime_hours >=0

    @property
    def overtime_hours(self):
        return self.__overtime_hours

    def calculate_salary(self):
        return super().calculate_salary() + self.overtime_hours *100000

    def get_info(self):
        return super().get_info() + (f" - Lương: {self.calculate_salary()}")

class Manager(Employee):
    def __init__(self, employee_id, name, base_salary, bonus):
        result = self.validate_bonus(bonus)
        if not result :
            raise ValueError("bonus không hợp lệ, không thể khởi tạo Contructor! ")
        super().__init__(employee_id, name, base_salary)
        self.__bonus = bonus

    @staticmethod
    def validate_bonus(bonus):
        if isinstance (bonus, bool):
            return False
        if not isinstance(bonus, int):
            return False
        return bonus >= 0

    @property
    def bonus(self):
        return self.__bonus

    def calculate_salary(self):
        return super().calculate_salary() + self.bonus

    def get_info(self):
        return super().get_info()+(f" - Lương: {self.calculate_salary()}")

def main():
    employee = Employee("E01", "An", 10000000)

    developer = Developer("E02", "Dương", 15000000, 10)

    manager = Manager("E03", "Minh", 20000000, 5000000)

    print(employee.calculate_salary())
    print(developer.calculate_salary())
    print(manager.calculate_salary())

    print(Employee.get_total_employees())

if __name__ == "__main__":
    main()
