from pr13_1 import find_pure_ne


game = [[(3, 3), (0, 5)], [(5, 0), (1, 1)]]
names = ["L", "R"]
payoffs_a = [(game[0][j][0], game[1][j][0]) for j in range(2)]
payoffs_b = [(row[0][1], row[1][1]) for row in game]
print(f"Сравнение L и R у A по столбцам: {payoffs_a}")
print(f"Сравнение L и R у B по строкам: {payoffs_b}")

# Сохраняем R игрока, если она строго лучше L в обоих случаях.
rows = [1] if all(r > l for l, r in payoffs_a) else [0, 1]
cols = [1] if all(r > l for l, r in payoffs_b) else [0, 1]
reduced = [[game[i][j] for j in cols] for i in rows]
original_ne = find_pure_ne(game)
reduced_ne = [(rows[i], cols[j]) for i, j in find_pure_ne(reduced)]
print(f"Сокращённая матрица: {reduced}")

for i, j in reduced_ne:
    a, b = game[i][j]
    print(f"Равновесие: ({names[i]}, {names[j]}) → {(a, b)}")
    print(f"Оно сохраняется в исходной игре: {(i, j) in original_ne}.")
    for r, row in enumerate(game):
        for c, (x, y) in enumerate(row):
            if x >= a and y >= b and (x > a or y > b):
                print(f"Парето-улучшение: ({names[r]}, {names[c]}) → {(x, y)}")
