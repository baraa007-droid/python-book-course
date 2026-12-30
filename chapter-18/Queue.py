"""Chapter 18: queue, FIFO (18.6), on the linked list."""
from LinkedList import LinkedList


class Queue:
    """Enqueue at the tail, dequeue from the head: both O(1)."""

    def __init__(self):
        self.items = LinkedList()

    def enqueue(self, e):
        self.items.add_last(e)

    def dequeue(self):
        return self.items.remove_first()   # None when empty

    def peek(self):
        if self.is_empty():
            return None
        return self.items.head.element

    def is_empty(self):
        return self.items.is_empty()

    def __len__(self):
        return self.items.size


if __name__ == "__main__":
    jobs = Queue()
    for name in ["report", "photo", "letter"]:
        jobs.enqueue(name)
    while not jobs.is_empty():
        print("printing", jobs.dequeue())
