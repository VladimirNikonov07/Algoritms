from fractions import Fraction


def best_answers(game, i, j):
    a, b = game[i][j]
    return (a == max(row[j][0] for row in game),
            b == max(cell[1] for cell in game[i]))


def find_pure_ne(game):
    return [(i, j) for i, row in enumerate(game)
            for j in range(len(row)) if all(best_answers(game, i, j))]


def find_mixed_ne_2x2(game):
    # Уравнения безразличия составляются отдельно для A и B.
    (a, e), (b, f) = game[0]
    (c, g), (d, h) = game[1]
    denominator_q = a - b - c + d
    denominator_p = e - f - g + h
    if denominator_p == 0 or denominator_q == 0:
        return None
    p = Fraction(h - g, denominator_p)
    q = Fraction(d - b, denominator_q)
    return (p, q) if 0 < p < 1 and 0 < q < 1 else None


if __name__ == "__main__":
    game = [[(4, 3), (1, 4)], [(3, 1), (2, 2)]]
    for i, row in enumerate(game):
        for j, payoff in enumerate(row):
            a, b = best_answers(game, i, j)
            print(f"A{i+1}, B{j+1} {payoff}: лучшие ответы A={a}, B={b}")
    pure = [(i + 1, j + 1) for i, j in find_pure_ne(game)]
    print(f"Чистое равновесие (номера стратегий): {pure}")
    print(f"A безразличен при q = {Fraction(1, 2)}.")
    print(f"Полностью смешанное равновесие: {find_mixed_ne_2x2(game)}.")
