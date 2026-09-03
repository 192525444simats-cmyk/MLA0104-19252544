adj = {}

total_edges = int(input("Enter number of edges: "))

print("Enter each edge (Source Destination):")

for _ in range(total_edges):
    u = input("Enter source: ")
    v = input("Enter destination: ")

    for node in [u, v]:
        if node not in adj:
            adj[node] = []

    adj[u].append(v)
    adj[v].append(u)

source = input("Enter start node: ")
target = input("Enter goal node: ")

def dfs(adj, cur, target, explored=None, trail=None):
    if explored is None:
        explored = set()
    if trail is None:
        trail = []

    explored.add(cur)
    trail.append(cur)

    if cur == target:
        return trail

    for nb in adj[cur]:
        if nb not in explored:
            outcome = dfs(adj, nb, target, explored, trail)
            if outcome:
                return outcome

    trail.pop()
    return None

outcome = dfs(adj, source, target)

if outcome:
    print("\nPath Found:")
    print(" -> ".join(outcome))
else:
    print("\nNo Path Found")
