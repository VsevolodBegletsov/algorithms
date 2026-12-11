from __future__ import annotations

from typing import Any


class Stack:
    def __init__(self: Stack) -> None:
        """Инициализация объекта"""
        self.items = []

    def __len__(self: Stack) -> int:
        """Возможность узнать количество элементов в стеке"""
        return len(self.items)

    def __bool__(self: Stack) -> bool:
        """Возможность узнать, пуст ли стек"""
        return bool(self.items)

    def push(self: Stack, item: Any) -> None:
        """Добавление элемента в стек"""
        if item:
            self.items.append(item)
        else:
            raise TypeError("Передан пустой элемент")

    def pop(self: Stack) -> Any:
        """Удаление элемента из стека"""
        check_empty(self)
        return self.items.pop()

    def peek(self: Stack) -> Any:
        """Просмотр следующего элемента стека"""
        check_empty(self)
        return self.items[-1]


def check_empty(stack: Stack) -> None:
    """Проверка заполненности стека"""
    if not bool(stack):
        raise IndexError("Стек пуст")
