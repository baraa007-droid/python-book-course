# Chapter 22.10 - nine tail problem: BFS over 512 states
from collections import deque


def flip(state, cell):
    r, c = divmod(cell, 3)
    cells = [(r, c), (r-1, c), (r+1, c), (r, c-1), (r, c+1)]
    result = state
    for x, y in cells:
        if 0 <= x < 3 and 0 <= y < 3:
            result ^= 1 << (8 - (x * 3 + y))
    return result


def solve(start):
    target = 511
    parent = {start: None}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if state == target:
            break
        for cell in range(9):
            nxt = flip(state, cell)
            if nxt not in parent:
                parent[nxt] = state
                queue.append(nxt)
    if target not in parent:
        return None
    path, state = [], target
    while state is not None:
        path.append(state)
        state = parent[state]
    return path[::-1]


path = solve(0)
print("states:", 2 ** 9, "target:", 511)
print("moves from all-heads:", len(path) - 1 if path else None)
