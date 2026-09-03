import heapq

adj = {}

num_edges = int(input("Enter number of edges: "))

print("Enter each edge (Source Destination Cost):")

for _ in range(num_edges):
    u, v, w = input().split()
    w = int(w)

    for node in [u, v]:
        if node not in adj:
            adj[node] = []

    adj[u].append((v, w))
    adj[v].append((u, w))

src = "A"
dest = "G"

def ucs(adj, src, dest):
    heap = [(0, src, [])]
    visited = set()

    while heap:
        total, cur, trail = heapq.heappop(heap)

        if cur in visited:
            continue

        visited.add(cur)
        trail = trail + [cur]

        if cur == dest:
            return trail, total

        for nb, w in adj[cur]:
            if nb not in visited:
                heapq.heappush(heap, (total + w, nb, trail))

    return None, None

path, total_cost = ucs(adj, src, dest)

if path:
    print("\nPath Found:")
    print(" -> ".join(path))
    print("Total Cost:", total_cost)
else:
    print("\nNo Path Found")
