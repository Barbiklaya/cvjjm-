def calc(a, b, op):
    if op == "+":
        return a + b

    if op == "-":
        return a - b

    if op == "*":
        return a * b

    if op == "/":
        if b == 0:
            return "Ошибка: деление на ноль"
        return a / b


print(calc(10, 0, "/"))
