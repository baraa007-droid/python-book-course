# Chapter 21 - What is hashing? (21.2)
# A hash function maps a key to an index in a hash table.

size = 10
table = [None] * size

for key in [25, 17, 34]:
    table[key % size] = key      # store at the computed index

print(table)
print("17 found at index", 17 % size, "->", table[17 % size])

# Collision: 25, 35 and 45 all map to index 5
for key in [25, 35, 45]:
    print(key, "->", key % size)
