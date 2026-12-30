"""Chapter 18: priority queue on a heap (18.7). Smaller = more urgent."""
import heapq


class PriorityQueue:
    def __init__(self):
        self.heap = []
        self.counter = 0

    def enqueue(self, priority, item):
        # Counter breaks ties by arrival order and stops item comparison.
        entry = (priority, self.counter, item)
        heapq.heappush(self.heap, entry)
        self.counter += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty priority queue")
        return heapq.heappop(self.heap)[2]

    def peek(self):
        if self.is_empty():
            return None
        return self.heap[0][2]

    def is_empty(self):
        return len(self.heap) == 0

    def __len__(self):
        return len(self.heap)


if __name__ == "__main__":
    pq = PriorityQueue()
    pq.enqueue(2, "email")
    pq.enqueue(1, "urgent")
    pq.enqueue(3, "backup")
    print(pq.dequeue(), pq.dequeue(), pq.dequeue())
