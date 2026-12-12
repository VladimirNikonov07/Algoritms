from pr12_1 import minimax


tree = [[1, 0, 0], [-1, 1], [0, -1], [0, 1]]
score, _ = minimax(tree)
paths = []
for branch, leaves in enumerate(tree, start=1):
    value, _ = minimax(leaves, False)
    print(f"Ветвь X{branch}: min{tuple(leaves)} = {value}")
    if value == score:
        # У O могут быть несколько равноценных ответов.
        for reply, result in enumerate(leaves, start=1):
            if result == value:
                paths.append((branch, reply))

print(f"Оценка корня X = {score}. Оптимальные линии:")
for branch, reply in paths:
    print(f"  X{branch} → O{reply} → {tree[branch - 1][reply - 1]}")
print("При оптимальной игре обоих — ничья.")
