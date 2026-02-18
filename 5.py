
from collections import deque

def safe(m, c):
    return m == 0 or m >= c

def solve():
    start = (3, 3, 0)   # (M_left, C_left, Boat_side)
    goal  = (0, 0, 1)
    q = deque([start])
    visited = set()

    while q:
        m, c, b = q.popleft()

        if (m, c, b) in visited:
            continue
        visited.add((m, c, b))
        print((m, c, b))

        if (m, c, b) == goal:
            return

        moves = [(1,0),(2,0),(0,1),(0,2),(1,1)]

        for dm, dc in moves:
            if b == 0:
                nm, nc, nb = m-dm, c-dc, 1
            else:
                nm, nc, nb = m+dm, c+dc, 0

            if 0 <= nm <= 3 and 0 <= nc <= 3 and \
               safe(nm, nc) and safe(3-nm, 3-nc):
                q.append((nm, nc, nb))

solve()
