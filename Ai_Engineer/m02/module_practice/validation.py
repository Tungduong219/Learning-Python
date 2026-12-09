def validate_order(price, quantity):
    if isinstance(price, bool):
        print("Giá không thể ở kiểu bool! ")
        return False
    if isinstance(quantity, bool):
        print("Số lượng không thể ở kiểu bool! ")
        return False
    if not isinstance(price, int):
        print("Giá tiền phải ở dạng số nguyên")
        return False
    if not isinstance(quantity, int):
        print("Số lượng phải ở dạng số nguyên")
        return False
    if (price<0):
        print("Giá phải là một số nguyên không âm")
        return False
    if (quantity <=0):
        print("Số lượng phải là một số nguyên dương !")
        return False
    return True