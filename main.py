import src.gcd as gcd
import src.sort as sort
from src.stack import Stack

#print(gcd.gcd_iter(36, 24))
#print(sort.quick_sort([78, 893, 624, -1, -2, 7483, -2 ,4783 ,214 ,34, -85.34]))

stack = Stack()
stack.pop()
print(stack.items)
print(stack.peek())
stack.push(10)
print(len(stack))
print(bool(stack))