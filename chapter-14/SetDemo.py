# Chapter 14 - Sets (14.3): unique, unordered elements

set1 = {"green", "red", "blue", "red"}  # duplicate red stored once
print(sorted(set1), len(set1))

set2 = set([7, 1, 2, 23, 2, 4, 5])
print(sorted(set2))
print("red in set1:", "red" in set1)
print("len/max/min/sum:", len(set2), max(set2), min(set2), sum(set2))

print("union", sorted(set1 | {"green", "yellow"}))
print("difference", sorted(set1 - {"green", "yellow"}))
print("intersection", sorted(set1 & {"green", "yellow"}))
print("symmetric difference", sorted(set1 ^ {"green", "yellow"}))
print("subset", {1, 2}.issubset({1, 2, 4}))
print("equal", {1, 2, 4} == {1, 4, 2})

set1.add("yellow")
print(sorted(set1))
set1.remove("yellow")
print(sorted(set1))
