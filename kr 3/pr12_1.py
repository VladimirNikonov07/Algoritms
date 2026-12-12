def minimax(tree, maximizing=True):
    if isinstance(tree, int):
        return tree, ()

    # Запоминаем ветвь вместе с оценкой, чтобы восстановить партию.
    candidates = []
    for index, child in enumerate(tree, start=1):
        score, path = minimax(child, not maximizing)
        candidates.append((score, (index,) + path))
    choose = max if maximizing else min
    return choose(candidates, key=lambda candidate: candidate[0])


if __name__ == "__main__":
    tree = [[5, 7, 2], [9, 4, 6], [3, 8, 1]]
    for index, leaves in enumerate(tree, start=1):
        score, _ = minimax(leaves, False)
        print(f"MIN {index}: min{tuple(leaves)} = {score}")
    score, path = minimax(tree)
    print(f"MAX: оценка корня = {score}.")
    print(f"MAX выбирает поддерево {path[0]}, ответ MIN — лист {path[1]}.")
