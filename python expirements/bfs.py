from collections import deque

adj = {}

edges = int(input("Enter number of edges: "))

print("Enter each edge (Source Destination):")

for _ in range(edges):
    a, b = input().split()
    for node in [a, b]:
        if node not in adj:
            adj[node] = []
    adj[a].append(b)
    adj[b].append(a)

source = input("Enter start node: ")
target = input("Enter goal node: ")

def bfs(adj, source, target):
    seen = set()
    q = deque([[source]])

    while q:
        trail = q.popleft()
        cur = trail[-1]

        if cur == target:
            return trail

        if cur not in seen:
            seen.add(cur)
            for nb in adj[cur]:
                updated = list(trail)
                updated.append(nb)
                q.append(updated)

    return None

found = bfs(adj, source, target)

if found:
    print("Path Found:")
    print(" -> ".join(found))
else:
    print("No Path Found")
