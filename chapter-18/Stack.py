"""Chapter 18: stack, LIFO (18.5), on the linked list and on a list."""
from LinkedList import LinkedList


class Stack:
    """Top of the stack is the head of the linked list: all O(1)."""

    def __init__(self):
        self.items = LinkedList()

    def push(self, e):
        self.items.add_first(e)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.remove_first()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items.head.element

    def is_empty(self):
        return self.items.is_empty()

    def __len__(self):
        return self.items.size


class ListStack:
    """Same interface on a built-in list; the end is the top."""

    def __init__(self):
        self.items = []

    def push(self, e):
        self.items.append(e)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def __len__(self):
        return len(self.items)


def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


if __name__ == "__main__":
    s = Stack()
    s.push(10)
    s.push(20)
    print(s.peek(), s.pop(), s.pop())     # 20 20 10
    print(balanced("({[]})"), balanced("([)]"))
