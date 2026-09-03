def minimax(level, idx, maximizer, leaves, limit):
    if level == limit:
        return leaves[idx]

    left = minimax(level + 1, idx * 2, not maximizer, leaves, limit)
    right = minimax(level + 1, idx * 2 + 1, not maximizer, leaves, limit)

    if maximizer:
        return max(left, right)
    else:
        return min(left, right)


leaf_nodes = [3, 5, 2, 9, 12, 5, 23, 23]

tree_height = int(input("Enter tree height: "))

best = minimax(0, 0, True, leaf_nodes, tree_height)

print("Optimal Value:", best)
