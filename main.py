from src.benchmark import *
from src.gcd import *
from src.generators import *
from src.sort import *
from src.stack import *

print(gcd_iter(36, 24))
print(quick_sort([78, 893, 624, -1, -2, 7483, -2, 4783, 214, 34, -85.34]))

stack = Stack()
stack.push()
print(stack.items)
print(stack.peek())
stack.push()
print(len(stack))
print(bool(stack))
