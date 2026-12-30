# Chapter 21 - Implementing a Set using hashing (21.8)
# Same hash-table engine as the map, but elements have no values.


class MyHashSet:
    def __init__(self):
        self.capacity = 4
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0
        self.threshold = 0.75

    def _index(self, e):
        return hash(e) % self.capacity

    def add(self, e):
        """Add if absent; return True if actually added."""
        i = self._index(e)
        if e in self.table[i]:
            return False
        self.table[i].append(e)
        self.size += 1
        if self.size > self.capacity * self.threshold:
            self._rehash()
        return True

    def contains(self, e):
        return e in self.table[self._index(e)]

    def remove(self, e):
        i = self._index(e)
        if e in self.table[i]:
            self.table[i].remove(e)
            self.size -= 1
            return True
        return False

    def is_empty(self):
        return self.size == 0

    def clear(self):
        self.capacity = 4
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0

    def __iter__(self):
        for bucket in self.table:
            yield from bucket

    def union(self, other):
        result = MyHashSet()
        for e in self:
            result.add(e)
        for e in other:
            result.add(e)
        return result

    def intersection(self, other):
        result = MyHashSet()
        for e in self:
            if other.contains(e):
                result.add(e)
        return result

    def difference(self, other):
        result = MyHashSet()
        for e in self:
            if not other.contains(e):
                result.add(e)
        return result

    def _rehash(self):
        old = self.table
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        for bucket in old:
            for e in bucket:
                self.table[self._index(e)].append(e)


if __name__ == "__main__":
    s = MyHashSet()
    print(s.add("Ali"), s.add("Ali"), s.size)   # True False 1
    s.add("Mona")
    print(s.contains("Ali"), s.remove("Ali"), s.size)
    a, b = MyHashSet(), MyHashSet()
    for x in [1, 2, 3, 4]:
        a.add(x)
    for x in [3, 4, 5]:
        b.add(x)
    print(sorted(a.union(b)))
    print(sorted(a.intersection(b)))
    print(sorted(a.difference(b)))
