def xor_all(heaps):
    result = 0
    for stones in heaps:
        result ^= stones
    return result


def winning_moves(heaps):
    # После выигрышного хода XOR должен стать нулём.
    xor = xor_all(heaps)
    moves = []
    for index, stones in enumerate(heaps):
        target = stones ^ xor
        if target < stones:
            moves.append((index, stones - target))
    return moves


if __name__ == "__main__":
    heaps = (1, 3, 5)
    moves = winning_moves(heaps)
    print(f"Кучки {heaps}. XOR = {xor_all(heaps):03b}₂ = {xor_all(heaps)}")
    for index, take in moves:
        print(f"Кучка {index + 1}: убрать {take}, останется {heaps[index] - take}.")

    if moves:
        index, take = moves[0]
        after = list(heaps)
        after[index] -= take
        print(f"Первый найденный ход: кучка {index + 1}, убрать {take}.")
        print(f"Новая позиция {tuple(after)}. XOR = {xor_all(after)}.")
    else:
        print("Выигрышных ходов нет.")
