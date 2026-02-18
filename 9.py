from itertools import permutations

def tsp(dist):
    cities = range(len(dist))
    min_cost = float('inf')

    for path in permutations(cities):
        cost = 0
        for i in range(len(path) - 1):
            cost += dist[path[i]][path[i+1]]
        cost += dist[path[-1]][path[0]]  # return to start

        min_cost = min(min_cost, cost)

    print("Minimum Cost:", min_cost)


# Distance matrix
dist = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

tsp(dist)
