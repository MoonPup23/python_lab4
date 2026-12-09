def fibonacci_recursive(n:int ) -> int:
    """Вычисление чисел Фибоначчи через рекурсию"""

    if type(n) is not int:
        raise TypeError(f'{n} некорректный тип')

    if n < 0:
        raise ValueError(f'{n} должен быть  >= 0')

    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)





def fibonacci_iterative(n:int) -> int:
    """Вычисление чисел Фибоначчи итеративно"""

    if type(n) is not int:
        raise TypeError(f'{n} некорректный тип')

    if n < 0:
        raise ValueError(f'{n} должен быть  >= 0')

    num1 = 0
    num2 = 1
    for i in range(n):
        sum_old = num1+num2
        num1 = num2
        num2 = sum_old

    return num1
