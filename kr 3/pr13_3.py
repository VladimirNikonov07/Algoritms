from fractions import Fraction
from itertools import combinations
from pr13_1 import find_mixed_ne_2x2, find_pure_ne


def expected_by_action(game, p, q):
    a = [sum(cell[0] * prob for cell, prob in zip(row, q))
         for row in game]
    b = [sum(row[j][1] * prob for row, prob in zip(game, p))
         for j in range(len(q))]
    return a, b


def check_mixture(game, p, q):
    a, b = expected_by_action(game, p, q)
    u_a = sum(prob * value for prob, value in zip(p, a))
    u_b = sum(prob * value for prob, value in zip(q, b))
    if u_a == max(a) and u_b == max(b):
        print("  A =", tuple(map(str, p)), "B =", tuple(map(str, q)))
        print(f"  Ожидаемые выигрыши: ({u_a}, {u_b}).")


game = [[(5, 5), (0, 3), (4, 2)],
        [(3, 0), (4, 4), (1, 5)],
        [(2, 4), (5, 1), (3, 3)]]
row_names = ("Top", "Middle", "Bottom")
col_names = ("Left", "Center", "Right")
pure = [(row_names[i], col_names[j]) for i, j in find_pure_ne(game)]
print(f"Чистые равновесия: {pure}")

print("Равновесия с двумя стратегиями у каждого:")
for rows in combinations(range(3), 2):
    for cols in combinations(range(3), 2):
        subgame = [[game[i][j] for j in cols] for i in rows]
        # Допустимое решение подыгры проверяем на полной матрице.
        pair = find_mixed_ne_2x2(subgame)
        if pair:
            p, q = pair
            row_probs = dict(zip(rows, (p, 1 - p)))
            col_probs = dict(zip(cols, (q, 1 - q)))
            check_mixture(game, [row_probs.get(i, 0) for i in range(3)],
                          [col_probs.get(j, 0) for j in range(3)])

print("Полностью смешанное равновесие (проверка ручного расчёта):")
full = [Fraction(n, 20) for n in (11, 7, 2)]
check_mixture(game, full, full)
