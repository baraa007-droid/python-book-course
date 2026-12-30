"""Chapter 18 mini project: urgent priority queue + normal FIFO queue."""
from PriorityQueue import PriorityQueue
from Queue import Queue
from Stack import Stack


def main():
    urgent = PriorityQueue()
    normal = Queue()
    undo = Stack()
    urgent.enqueue(1, "fix server")
    normal.enqueue("write report")
    normal.enqueue("send email")
    done = [urgent.dequeue(), normal.dequeue(), normal.dequeue()]
    for task in done:
        undo.push(task)
        print("done:", task)
    print("undo last:", undo.pop())


if __name__ == "__main__":
    main()
