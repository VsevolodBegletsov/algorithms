def check_errors(stack: Stack) -> None:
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
        self.items.append(item)

    def pop(self):
        check_errors(self)
        return self.items.pop()

    def peek(self):
        check_errors(self)
        return self.items[-1]