import heapq

nodes = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 6)],
    'C': [('F', 5)],
    'D': [],
    'E': [('F', 1)],
    'F': []
}

h_vals = {
    'A': 6,
    'B': 4,
    'C': 2,
    'D': 3,
    'E': 1,
    'F': 0
}

def find_path(src, dest):
    heap = []
    heapq.heappush(heap, (0, src))

    cost_so_far = {src: 0}
    came_from = {src: None}

    while heap:
        _, cur = heapq.heappop(heap)

        if cur == dest:
            route = []
            while cur:
                route.append(cur)
                cur = came_from[cur]
            return route[::-1]

        for nb, w in nodes[cur]:
            new_g = cost_so_far[cur] + w
            if nb not in cost_so_far or new_g < cost_so_far[nb]:
                cost_so_far[nb] = new_g
                f = new_g + h_vals[nb]
                heapq.heappush(heap, (f, nb))
                came_from[nb] = cur

    return None

src = 'A'
dest = 'F'

route = find_path(src, dest)

if route:
    print("Shortest Path:", " -> ".join(route))
else:
    print("No Path Found")
