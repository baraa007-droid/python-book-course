def bucket_sort(lst):
    n = len(lst)
    buckets = [[] for _ in range(n)]
    for x in lst:
        buckets[min(int(x * n), n - 1)].append(x)
    result = []
    for b in buckets:
        result.extend(sorted(b))
    return result

def counting_sort(lst, max_val):
    count = [0] * (max_val + 1)
    for x in lst:
        count[x] += 1
    result = []
    for v, c in enumerate(count):
        result.extend([v] * c)
    return result

def radix_sort(lst):
    if not lst:
        return lst
    max_val = max(lst)
    exp = 1
    while max_val // exp > 0:
        buckets = [[] for _ in range(10)]
        for x in lst:
            buckets[(x // exp) % 10].append(x)
        lst = [x for b in buckets for x in b]
        exp *= 10
    return lst

if __name__ == "__main__":
    print(bucket_sort([0.42, 0.32, 0.23, 0.52, 0.25, 0.47]))
    print(counting_sort([4, 2, 2, 8, 3, 3, 1], 8))
    print(radix_sort([170, 45, 75, 90, 802, 24, 2, 66]))
