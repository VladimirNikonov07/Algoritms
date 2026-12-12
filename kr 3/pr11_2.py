from pr11_1 import winning_moves, xor_all


def legal_moves(heaps):
    for index, stones in enumerate(heaps):
        for take in range(1, stones + 1):
            after = list(heaps)
            after[index] -= take
            yield index, take, tuple(after)


def simulate(heaps):
    player = 1
    while any(heaps):
        moves = winning_moves(heaps)
        # При XOR = 0 победного хода нет. Выбираем первый допустимый.
        index, take, after = next(legal_moves(heaps))
        if moves:
            index, take = moves[0]
            updated = list(heaps)
            updated[index] -= take
            after = tuple(updated)
        print(f"Игрок {player}: кучка {index + 1}, −{take} → "
              f"{after}, XOR = {xor_all(after)}")
        heaps = after
        player = 3 - player
    return 3 - player


heaps = (2, 3, 4, 5)
print(f"Позиция {heaps}. XOR = {xor_all(heaps)}.")
moves = list(legal_moves(heaps))
print("XOR после каждого первого хода (берём 1, 2, ... камней):")
for index, stones in enumerate(heaps):
    results = [xor_all(after) for i, _, after in moves if i == index]
    print(f"  Кучка {index + 1} ({stones} камней): {results}")
assert all(xor_all(after) != 0 for _, _, after in moves)
print(f"Проверено ходов: {len(moves)}. Все XOR ненулевые.")
print("Партия двух компьютеров:")
winner = simulate(heaps)
print(f"Победил игрок {winner}.")
