from queue import PriorityQueue

adj = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

h_table = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 4,
    'G': 0
}

destination = 'G'

src = input("Enter start node: ")

visited = set()
pq = PriorityQueue()
pq.put((h_table[src], src))

print("Traversal:")

while not pq.empty():
    h, cur = pq.get()

    if cur not in visited:
        print(cur, end=" ")
        visited.add(cur)

        if cur == destination:
            print("\nGoal Reached!")
            break

        for nb in adj[cur]:
            if nb not in visited:
                pq.put((h_table[nb], nb))
else:
    print("\nGoal Not Found!")
