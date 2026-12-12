from fractions import Fraction


values = {"A": 120, "B": 150, "C": 90, "D": 175}
ordered = sorted(values, key=values.get, reverse=True)
winner, runner_up = ordered[:2]
top, second = values[winner], values[runner_up]

print("Расчёт для заданных оценок (тыс. руб.):")
english_price = second + 1
dutch_start, dutch_step = 200, 25
dutch_price = next(price for price in range(dutch_start, -1, -dutch_step)
                   if price <= top)
results = [("Английский", english_price), ("Голландский", dutch_price),
           ("Закрытый первой цены", top), ("Аукцион Викри", second)]
for auction, price in results:
    print(f"  {auction}: {winner}, цена {price}.")

print("Излишек B на аукционе Викри:")
max_other = max(v for bidder, v in values.items() if bidder != "B")
for bid in (150, 200):
    surplus = values["B"] - max_other if bid > max_other else 0
    print(f"  Ставка {bid}: излишек {surplus}.")

# Непрерывная модель: независимые оценки U[0, 200].
n, upper = len(values), 200
second_mean = upper * Fraction(n - 1, n + 1)
top_mean = upper * Fraction(n, n + 1)
first_mean = Fraction(n - 1, n) * top_mean
print("Ожидаемый доход в непрерывной модели (тыс. руб.):")
for (auction, _), revenue in zip(results, (second_mean, first_mean,
                                           first_mean, second_mean)):
    print(f"  {auction}: {revenue}.")
