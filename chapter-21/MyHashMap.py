# Chapter 21 - Implementing a Map using hashing (21.7)
# Separate chaining with automatic rehashing at load factor 0.75.


class MyHashMap:
    def __init__(self):
        self.capacity = 4
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0
        self.threshold = 0.75

    def _index(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):
        """Insert or update; return the old value or None."""
        i = self._index(key)
        for entry in self.table[i]:
            if entry[0] == key:
                old = entry[1]
                entry[1] = value
                return old
        self.table[i].append([key, value])
        self.size += 1
        if self.size > self.capacity * self.threshold:
            self._rehash()
        return None

    def get(self, key):
        i = self._index(key)
        for entry in self.table[i]:
            if entry[0] == key:
                return entry[1]
        return None

    def remove(self, key):
        i = self._index(key)
        for j, entry in enumerate(self.table[i]):
            if entry[0] == key:
                self.size -= 1
                return self.table[i].pop(j)[1]
        return None

    def contains(self, key):
        i = self._index(key)
        return any(entry[0] == key for entry in self.table[i])

    def is_empty(self):
        return self.size == 0

    def clear(self):
        self.capacity = 4
        self.table = [[] for _ in range(self.capacity)]
        self.size = 0

    def keys(self):
        return [k for bucket in self.table for k, v in bucket]

    def values(self):
        return [v for bucket in self.table for k, v in bucket]

    def items(self):
        return [(k, v) for bucket in self.table for k, v in bucket]

    def _rehash(self):
        old = self.table
        self.capacity *= 2
        self.table = [[] for _ in range(self.capacity)]
        for bucket in old:
            for key, value in bucket:
                self.table[self._index(key)].append([key, value])


if __name__ == "__main__":
    m = MyHashMap()
    m.put("Ali", 90)
    m.put("Mona", 85)
    m.put("Omar", 78)
    m.put("Ali", 95)                 # update, size stays 3
    print(m.get("Ali"), m.size)      # 95 3
    print(m.remove("Mona"), m.size)  # 85 2
    print(sorted(m.keys()))
    for k in ["a", "b", "c", "d"]:   # triggers rehashing
        m.put(k, 1)
    print("capacity", m.capacity, "size", m.size)
