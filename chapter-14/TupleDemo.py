# Chapter 14 - Tuples (14.2): fixed sequences

tuple1 = ("green", "red", "blue")
print(tuple1)

tuple2 = tuple([7, 1, 2, 23, 4, 5])
print(tuple2)
print("length is", len(tuple2))
print("max is", max(tuple2), "min is", min(tuple2), "sum is", sum(tuple2))
print("first element is", tuple2[0], "last is", tuple1[-1])
print("combined", tuple1 + tuple2)
print("duplicated", 2 * tuple1)
print("slice", tuple2[2:4])
print("2 in tuple2:", 2 in tuple2)
for v in tuple1:
    print(v, end=" ")
print()

lst = list(tuple2)
lst.sort()
sorted_tuple = tuple(lst)
print("sorted", sorted_tuple)
print(sorted_tuple == (1, 2, 4, 5, 7, 23))
