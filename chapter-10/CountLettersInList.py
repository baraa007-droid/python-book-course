# 10.9 - count occurrences of each letter
import random

def createList(n=100):
    chars = []
    for i in range(n):
        chars.append(chr(random.randint(ord('a'), ord('z'))))
    return chars

def countLetters(chars):
    counts = 26 * [0]
    for ch in chars:
        counts[ord(ch) - ord('a')] += 1
    return counts

random.seed(3)
chars = createList(20)
print(''.join(chars))
counts = countLetters(chars)
for i in range(26):
    if counts[i] > 0:
        print(chr(i + ord('a')), counts[i])
