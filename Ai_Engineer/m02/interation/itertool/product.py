from itertools import product


def generate_configs(learning_rate, batch_size):
    return [{"learning_rate":lr,"batch_size":bs} for lr, bs in product(learning_rate,batch_size)]

def main():
    assert generate_configs([0.001, 0.01], [16, 32]) == [
        {"learning_rate": 0.001, "batch_size": 16},
        {"learning_rate": 0.001, "batch_size": 32},
        {"learning_rate": 0.01, "batch_size": 16},
        {"learning_rate": 0.01, "batch_size": 32}
    ]

    assert generate_configs([], [16, 32]) == []

    assert generate_configs([0.001], []) == []

    assert generate_configs([0.01], [64]) == [
        {"learning_rate": 0.01, "batch_size": 64}
    ]

    print("Kiểm thử thành công!")

if __name__ == "__main__":
    main()