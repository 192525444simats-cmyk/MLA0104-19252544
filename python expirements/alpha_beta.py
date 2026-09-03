UPPER = 1000
LOWER = -1000

def prune(level, idx, is_maximizer, leaves, a, b, max_level):
    if level == max_level:
        return leaves[idx]

    if is_maximizer:
        top = LOWER
        for c in range(2):
            score = prune(level + 1, idx * 2 + c, False, leaves, a, b, max_level)
            top = max(top, score)
            a = max(a, top)
            if b <= a:
                break
        return top
    else:
        bottom = UPPER
        for c in range(2):
            score = prune(level + 1, idx * 2 + c, True, leaves, a, b, max_level)
            bottom = min(bottom, score)
            b = min(b, bottom)
            if b <= a:
                break
        return bottom


leaf_nodes = [3, 5, 2, 9, 12, 5, 23, 23]

tree_height = int(input("Enter tree height: "))

best_val = prune(0, 0, True, leaf_nodes, LOWER, UPPER, tree_height)

print("Optimal Value:", best_val)
