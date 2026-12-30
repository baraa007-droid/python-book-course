"""Chapter 18: a singly linked list built from nodes (18.2-18.4)."""


class Node:
    def __init__(self, element, nxt=None):
        self.element = element
        self.next = nxt


class LinkedIterator:
    """Explicit iterator (18.3): one pass, then StopIteration."""

    def __init__(self, head):
        self.current = head

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        value = self.current.element
        self.current = self.current.next
        return value


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def add_first(self, e):
        self.head = Node(e, self.head)
        if self.tail is None:
            self.tail = self.head
        self.size += 1

    def add_last(self, e):
        node = Node(e)
        if self.tail is None:
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def add(self, index, e):
        if index == 0:
            self.add_first(e)
            return
        if index >= self.size:
            self.add_last(e)
            return
        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
        prev.next = Node(e, prev.next)
        self.size += 1

    def get(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.element

    def index_of(self, e):
        current, i = self.head, 0
        while current is not None:
            if current.element == e:
                return i
            current, i = current.next, i + 1
        return -1

    def contains(self, e):
        return self.index_of(e) != -1

    def set(self, index, e):
        if index < 0 or index >= self.size:
            raise IndexError("index out of range")
        current = self.head
        for _ in range(index):
            current = current.next
        old = current.element
        current.element = e
        return old

    def remove_first(self):
        if self.head is None:
            return None
        removed = self.head.element
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return removed

    def remove_last(self):
        if self.size <= 1:
            return self.remove_first()
        prev = self.head
        while prev.next is not self.tail:
            prev = prev.next
        removed = self.tail.element
        prev.next = None
        self.tail = prev
        self.size -= 1
        return removed

    def remove(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("index out of range")
        if index == 0:
            return self.remove_first()
        prev = self.head
        for _ in range(index - 1):
            prev = prev.next
        removed = prev.next.element
        prev.next = prev.next.next
        if prev.next is None:
            self.tail = prev
        self.size -= 1
        return removed

    def clear(self):
        self.head = self.tail = None
        self.size = 0

    def show(self):
        return list(self)

    def __iter__(self):
        # Generator version (18.4): same behaviour, less code.
        current = self.head
        while current is not None:
            yield current.element
            current = current.next

    def __len__(self):
        return self.size


if __name__ == "__main__":
    lst = LinkedList()
    for v in [5, 15, 25]:
        lst.add_last(v)
    lst.add_first(1)
    lst.add_last(35)
    print(lst.show(), lst.size)          # [1, 5, 15, 25, 35] 5
    print(lst.remove_first(), lst.show())
    print(lst.get(1), lst.index_of(25), lst.contains(99))
    print(sum(lst), list(lst), max(lst))
    it = LinkedIterator(lst.head)
    print(next(it), list(it))
