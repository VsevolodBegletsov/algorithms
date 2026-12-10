def check_empty(stack: Stack) -> None:
    if len(stack) == 0:
        raise IndexError("Стек пуст")

class Stack:
    def __init__(self):
        self.items = []

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return bool(self.items)

    def push(self, item):
        if item:
            self.items.append(item)
        else:
            raise TypeError("Передан пустой элемент")

    def pop(self):
        check_empty(self)
        return self.items.pop()

    def peek(self):
        check_empty(self)
        return self.items[-1]