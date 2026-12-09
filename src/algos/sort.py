def selection_sort(n: list[int]) -> list[int]:
    """Реализация сортировки выбором

    Принцип работы:
    По условию лабы копируем список. Проверяем данные.
    Проходимся 2 циклами по списку, за мин. число берем первое число
    и его индекс, а дальше просто меняем индексы если одно число больше или меньше.

    Функция проверяет входные данные:
    1. Проверка на то, что подается в функцию именно список
    2. Проверка на то, что в списке тип данных int

    Возвращает новый список
    """

    if not isinstance(n, list):
        raise TypeError(f'{n} должно быть списком')

    if any(type(x) is not int for x in n):
        raise TypeError('Все элементы списка должны быть целым числом')

    arr = n.copy()

    for i in range(len(arr) - 1):
        min_in = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_in]:
                min_in = j

        arr_old = arr[i]
        arr[i] = arr[min_in]
        arr[min_in] = arr_old

    return arr


def quick_sort(n: list[int]) -> list[int]:
    """Реализация быстрой сортировки

    Принцип работы:
    В основе быстрой сортировки лежит принцип разделяй и властвуй.
    За базовый случай берется проверка на длину списка меньше двух.
    Дальше функция находит опорный элемент - pivot. Дальше я разделяю
    список на подмассивы один, который меньше опорного, другой больше и еще один равен.
    Далее рекурсивно доходим до базового случая. Потом просто объединяем то, что получили

    Функция проверяет входные данные:
    1. Проверка на то, что подается в функцию именно список
    2. Проверка на то, что в списке тип данных int

    """

    if not isinstance(n, list):
        raise TypeError(f'{n} должно быть списком')

    if any(type(x) is not int for x in n):
        raise TypeError('Все элементы списка должны быть целым числом')

    if len(n) < 2:
        return n.copy()
    else:
        pivot = n[len(n) // 2]
        left = [i for i in n if i < pivot]
        mid = [i for i in n if i == pivot]
        right = [i for i in n if i > pivot]

        return quick_sort(left) + mid + quick_sort(right)


def quick_select(n: list[int], k: int) -> int:
    """Реализация алгоритма быстрого выбора

    Принцип работы почти как у быстрой сортировки, но тут мы не сортируем весь массив, а
    просто находим К элемент по величине. Опять выбираем опорный элемент и цифры которые меньше опорного влево
    больше опорного вправо. Дальше рекурсией находится этот элемент К.

     Проверка на список, и целые числа, а также проверка на корректность К (инт и значение от 1 до длины списка н)

    """

    if not isinstance(n, list):
        raise TypeError(f'{n} должно быть списком')

    if any(type(x) is not int for x in n):
        raise TypeError('Все элементы списка должны быть целым числом')

    if type(k) is not int:
        raise TypeError(f'{k} должно быть целым числом')

    if k < 1 or k > len(n):
        raise ValueError(f'{k} должно быть больше одного или не длиннее длины массива')

    pivot = n[len(n) // 2]
    left = [i for i in n if i < pivot]
    mid = [i for i in n if i == pivot]
    right = [i for i in n if i > pivot]

    if k <= len(left):
        return quick_select(left, k)

    elif k <= len(left) + len(mid):
        return pivot

    else:
        return quick_select(right, k - len(left) - len(mid))
