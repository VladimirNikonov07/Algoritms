from fractions import Fraction
from itertools import combinations
from math import factorial
from reportlab.graphics import renderPDF
from reportlab.graphics.charts.barcharts import VerticalBarChart
from reportlab.graphics.shapes import Drawing, String
from reportlab.lib.colors import HexColor


def shapley_value(players, values):
    result = {}
    n = len(players)
    for player in players:
        others = [name for name in players if name != player]
        share = Fraction(0)
        for size in range(n):
            weight = Fraction(factorial(size) * factorial(n - size - 1),
                              factorial(n))
            for subset in combinations(others, size):
                group = frozenset(subset)
                share += weight * (values[group | {player}] - values[group])
        result[player] = share
    return result


def plot_shares(shares):
    drawing = Drawing(515, 282)
    drawing.add(String(48, 254, "Shapley values", fontName="Helvetica-Bold",
                       fontSize=15, fillColor=HexColor("#243746")))
    chart = VerticalBarChart()
    chart.x, chart.y, chart.width, chart.height = 58, 46, 415, 180
    chart.data = [[float(share) for share in shares.values()]]
    chart.categoryAxis.categoryNames = list(shares)
    chart.categoryAxis.labels.fontSize = 12
    chart.valueAxis.valueMin, chart.valueAxis.valueMax = 0, 9
    chart.valueAxis.valueStep = 1
    chart.barSpacing, chart.groupSpacing = 4, 23
    chart.bars[0].fillColor = HexColor("#397a99")
    chart.barLabelFormat = "%.2f"
    chart.barLabels.nudge = 8
    drawing.add(chart)
    renderPDF.drawToFile(drawing, "shapley.pdf")


players = "ABCD"
data = {"": 0, "A": 5, "B": 3, "C": 2, "D": 1,
        "AB": 10, "AC": 9, "AD": 8, "BC": 6, "BD": 5, "CD": 4,
        "ABC": 14, "ABD": 13, "ACD": 12, "BCD": 11, "ABCD": 20}
values = {frozenset(key): value for key, value in data.items()}
shares = shapley_value(players, values)
for player, share in shares.items():
    print(f"φ({player}) = {share} ≈ {float(share):.4f}")
total = sum(shares.values())
print(f"Эффективность: сумма {total}, v(ABCD) = {data['ABCD']}.")

# Ядро проверяется для всех 16 коалиций, включая пустую и полную.
violations = []
print("Коалиция   v(S)   Сумма долей   Запас")
for key, value in data.items():
    payout = sum(shares[player] for player in key)
    margin = payout - value
    print(f"{key or '∅':8} {value:>6} {str(payout):>12} {str(margin):>8}")
    if margin < 0:
        violations.append(key)
print(f"Нарушения: {violations}.")
print("В ядре:", total == data["ABCD"] and not violations)
plot_shares(shares)
print("Диаграмма сохранена в shapley.pdf.")
