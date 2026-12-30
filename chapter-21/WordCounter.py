# Chapter 21 - Mini project: word counter with a dict + unique words set

text = "python is fun and python is fast"
counts = {}
for w in text.split():
    counts[w] = counts.get(w, 0) + 1

print(counts)
print("unique words:", len(set(text.split())))

# Remove duplicates from a list, keeping first-appearance order
data = [5, 3, 5, 1, 3, 5, 2]
unique, seen = [], set()
for x in data:
    if x not in seen:
        seen.add(x)
        unique.append(x)
print(unique)
