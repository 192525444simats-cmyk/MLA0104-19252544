from queue import PriorityQueue

target_state = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

initial_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
]

def misplaced(state):
    wrong = 0
    for r in range(3):
        for c in range(3):
            if state[r][c] != 0 and state[r][c] != target_state[r][c]:
                wrong += 1
    return wrong

pq = PriorityQueue()
pq.put((misplaced(initial_state), initial_state))

explored = []

moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]

while not pq.empty():
    h, cur = pq.get()

    print("Current State:")
    for row in cur:
        print(row)
    print("Heuristic =", misplaced(cur))

    if cur == target_state:
        print("\nGoal State Reached!")
        break

    explored.append(cur)

    blank_r, blank_c = 0, 0
    for r in range(3):
        for c in range(3):
            if cur[r][c] == 0:
                blank_r, blank_c = r, c

    for dr, dc in moves:
        nr = blank_r + dr
        nc = blank_c + dc

        if 0 <= nr < 3 and 0 <= nc < 3:
            next_state = [row[:] for row in cur]
            next_state[blank_r][blank_c], next_state[nr][nc] = next_state[nr][nc], next_state[blank_r][blank_c]

            if next_state not in explored:
                pq.put((misplaced(next_state), next_state))
