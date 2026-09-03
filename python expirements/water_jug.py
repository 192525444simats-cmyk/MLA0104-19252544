from collections import deque

def solve_water_jug():
    seen = set()
    q = deque([(0, 0)])

    while q:
        jug1, jug2 = q.popleft()

        if (jug1, jug2) in seen:
            continue

        seen.add((jug1, jug2))
        print((jug1, jug2))

        if jug1 == 2:
            print("Goal Reached!")
            return

        possible = [
            (4, jug2),
            (jug1, 3),
            (0, jug2),
            (jug1, 0),
            (min(4, jug1 + jug2), jug2 - (min(4, jug1 + jug2) - jug1)),
            (jug1 - (min(3, jug1 + jug2) - jug2), min(3, jug1 + jug2))
        ]

        for state in possible:
            if state not in seen:
                q.append(state)

solve_water_jug()
