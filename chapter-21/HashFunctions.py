# Chapter 21 - Hash functions and hash codes (21.3)

def hash_code(s):
    """Polynomial hash code for a string: mix with 31."""
    h = 0
    for ch in s:
        h = h * 31 + ord(ch)
    return h

print(hash_code("abc"))            # 96354
print(hash_code("abc") % 10)       # index in a table of size 10

print(hash(42))                    # int hash code
print(hash("Ali") == hash("Ali"))  # equal keys, equal codes
print(hash(1) == hash(1.0))        # equal numbers, equal codes


class Point:
    """A custom class usable as a dict key / set element.
    __eq__ and __hash__ are defined together from the same data."""

    def __init__(self, x, y):
        self.x, self.y = x, y

    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):
        return hash((self.x, self.y))


points = {Point(1, 2): "A"}
print(points[Point(1, 2)])         # found: same hash, equal
print(hash(Point(1, 2)) == hash(Point(1, 2)))
