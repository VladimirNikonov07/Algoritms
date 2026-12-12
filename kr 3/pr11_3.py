from pr11_1 import winning_moves, xor_all


def misere_nim_winner(heaps):
    nonempty = [stones for stones in heaps if stones > 0]
    # Если остались единичные кучки, каждый ход убирает ровно одну.
    if all(stones == 1 for stones in nonempty):
        return 1 if len(nonempty) % 2 == 0 else 2
    return 1 if xor_all(nonempty) else 2


heaps = (7, 7, 7)
print(f"Позиция {heaps}. XOR = {xor_all(heaps)}.")
normal = 1 if xor_all(heaps) else 2
print(f"Обычный Ним: игрок {normal}.")
for index, take in winning_moves(heaps):
    print(f"  Кучка {index + 1}: снять {take}, XOR после хода = 0.")
print(f"Misère Nim: игрок {misere_nim_winner(heaps)}.")

print("Проверка Misère Nim:")
for position in [(1, 1, 1), (1, 1), (2, 2), (3, 4, 5), (1, 2, 3)]:
    print(f"  {position} → игрок {misere_nim_winner(position)}")
