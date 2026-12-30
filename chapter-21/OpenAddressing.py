# Chapter 21 - Handling collisions using open addressing (21.4)
# Linear probing, quadratic probing, double hashing, tombstone deletion.

DELETED = object()  # tombstone marker


class LinearProbeTable:
    def __init__(self, size=10):
        self.table = [None] * size
        self.size = size

    def add(self, key):
        i = key % self.size
        while self.table[i] is not None and self.table[i] is not DELETED:
            if self.table[i] == key:
                return False
            i = (i + 1) % self.size
        self.table[i] = key
        return True

    def find(self, key):
        i = key % self.size
        while self.table[i] is not None:
            if self.table[i] == key:
                return i
            i = (i + 1) % self.size
        return -1

    def remove(self, key):
        i = self.find(key)
        if i == -1:
            return False
        self.table[i] = DELETED   # tombstone, not empty: keep chain intact
        return True


t = LinearProbeTable()
for key in [25, 35, 45]:
    t.add(key)
print(t.table[5:8])          # [25, 35, 45]
print(t.find(45), t.find(55))
t.remove(35)
print(t.find(45))            # still found thanks to the tombstone


def quadratic_slots(base, size, steps=4):
    return [(base + i * i) % size for i in range(steps)]


def double_hash_slots(key, size, steps=4):
    h1 = key % size
    h2 = 1 + key % (size - 2)
    return [(h1 + i * h2) % size for i in range(steps)]


print(quadratic_slots(5, 11))
print(double_hash_slots(25, 11), double_hash_slots(36, 11))
