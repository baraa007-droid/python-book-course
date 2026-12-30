# Chapter 14 - Set vs list performance (14.4)
import random
import time

NUMBER_OF_ELEMENTS = 10000
lst = list(range(NUMBER_OF_ELEMENTS))
random.shuffle(lst)
s = set(lst)

start = time.time()
for i in range(NUMBER_OF_ELEMENTS):
    i in s
print("set membership ms:", int((time.time() - start) * 1000))

start = time.time()
for i in range(NUMBER_OF_ELEMENTS):
    i in lst
print("list membership ms:", int((time.time() - start) * 1000))

start = time.time()
for i in range(NUMBER_OF_ELEMENTS):
    s.remove(i)
print("set removal ms:", int((time.time() - start) * 1000))

start = time.time()
for i in range(NUMBER_OF_ELEMENTS):
    lst.remove(i)
print("list removal ms:", int((time.time() - start) * 1000))
