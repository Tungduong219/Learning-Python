class Employee:
    total_product = 0
    def __init__(self, employee_id, name, base_salary):
        self.__employee_id = employee_id
        self.__name = name
        self.__base_salary = base_salary
        Employee.total_employee+=1
