class Queue:
    """Реализация очереди по принципу первый зашел - первый вышел.
    При операции над пустой очередью возвращается IndexError
    """

    def __init__(self) -> None:
        self.items: list[int] = []

    def add(self, value) -> None:
        """Добавление элемента в конец очереди"""
        self.items.append(value)

    def delete(self):
        """Удаления первого из очереди"""
        if len(self.items) == 0:
            raise IndexError('Очередь пуста!!!')

        return self.items.pop(0)

    def next(self) -> int:
        """Просмотр следующего на выход из очереди"""

        if len(self.items) == 0:
            raise IndexError('Очередь пуста!!!')

        return self.items[0]

    def __len__(self) -> int:
        return len(self.items)

    def __bool__(self) -> bool:
        return len(self.items) > 0
