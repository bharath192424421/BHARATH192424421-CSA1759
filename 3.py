from collections import deque

def water_jug():
    jug1, jug2, target = 4, 3, 2
    q = deque([(0, 0)])
    visited = set()

    while q:
        a, b = q.popleft()
        if (a, b) in visited:
            continue
        visited.add((a, b))
        print(a, b)

        if a == target or b == target:
            break

        q += [
            (4, b), (a, 3),
            (0, b), (a, 0),
            (min(4, a+b), max(0, a+b-4)),
            (max(0, a+b-3), min(3, a+b))
        ]

water_jug()
