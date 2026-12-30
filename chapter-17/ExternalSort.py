import heapq

def external_sort_simulation(data, chunk_size=3):
    runs = [sorted(data[i:i + chunk_size])
            for i in range(0, len(data), chunk_size)]
    return runs, list(heapq.merge(*runs))

if __name__ == "__main__":
    runs, result = external_sort_simulation([9, 3, 7, 1, 8, 2, 6, 4, 5])
    print(runs)
    print(result)
