def print_sequence(n):
    """
    Выводит n первых элементов последовательности 122333444455555...
    """
    if n <= 0:
        print("n должно быть больше 0")
        return

    count = 0
    current_number = 1
    result = []

    while count < n:
        for _ in range(current_number):
            if count < n:
                result.append(str(current_number))
                count += 1
            else:
                break
        current_number += 1
    print(" ".join(result))


if __name__ == "__main__":
    try:
        n_input = int(input("Введите количество элементов n: "))
        print_sequence(n_input)
    except ValueError:
        print("Пожалуйста, введите целое число.")
