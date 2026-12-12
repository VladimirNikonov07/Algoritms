from math import inf
from pr12_1 import minimax


def alphabeta(tree, alpha, beta, maximizing, visited, path=""):
    if isinstance(tree, int):
        visited.append(tree)
        return tree
    label = ("MAX" if maximizing else "MIN") + path
    best = -inf if maximizing else inf
    for index, child in enumerate(tree, start=1):
        branch = f"{path}.{index}" if path else f" {index}"
        value = alphabeta(child, alpha, beta, not maximizing, visited, branch)
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        # Границы относятся к текущему узлу и не меняют оценки листьев.
        print(f"{label} ← {value}: α = {alpha}, β = {beta}")
        if alpha >= beta:
            remaining = tree[index:]
            if remaining:
                print(f"  Отсечение в {label}: {remaining}")
            break
    return best


tree = [[4, 8, 6], [2, 9, 5], [7, 3, 8]]
visited = []
print("Корень MAX: α = −∞, β = +∞. Обход слева направо.")
score = alphabeta(tree, -inf, inf, True, visited)
plain_score, path = minimax(tree)
print(f"Посещённые листья: {visited}")
total = sum(len(branch) for branch in tree)
print(f"Минимакс: оценка {plain_score}, ветвь {path[0]}, листьев {total}.")
print(f"α-β-отсечение: оценка {score}, листьев {len(visited)}.")
