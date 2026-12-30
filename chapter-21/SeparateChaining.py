# Chapter 21 - Handling collisions using separate chaining (21.5)
# Each table slot is a bucket (list) holding all keys that map to it.

table = [[] for _ in range(10)]   # independent list per bucket
for key in [25, 17, 35, 45]:
    table[key % 10].append(key)

print(table[5])                    # [25, 35, 45]
print(table[7])                    # [17]
print(45 in table[45 % 10])        # search only one bucket

table[5].remove(35)                # deletion is simple with chaining
print(table[5], 45 in table[5])

# Load factor and rehashing (21.6): bigger table, redistribute
keys = [12, 7, 22, 9]
for size in [5, 11]:
    buckets = [[] for _ in range(size)]
    for key in keys:
        buckets[key % size].append(key)
    print(size, [b for b in buckets if b], "load", len(keys) / size)
