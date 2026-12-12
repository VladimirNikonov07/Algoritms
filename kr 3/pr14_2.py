from fractions import Fraction
from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Circle, Drawing, Line, Polygon, String
from reportlab.lib.colors import HexColor


def nash_bargaining(total, d):
    # Участники получают одинаковый прирост к точке разногласия.
    remaining = total - sum(d)
    if remaining < 0:
        raise ValueError("Нет индивидуально рационального соглашения.")
    delta = Fraction(remaining, 2)
    return d[0] + delta, d[1] + delta


def plot_bargaining(total, d, solution):
    drawing = Drawing(515, 335)
    axis = HexColor("#263746")
    edge = HexColor("#155f86")
    scale = 28

    def point(x, y):
        return 45 + scale * x, 44 + scale * y

    def polygon(vertices, fill):
        points = [v for vertex in vertices for v in point(*vertex)]
        drawing.add(Polygon(points, fillColor=HexColor(fill),
                            strokeColor=None))

    x, y = d
    end_left, end_right = (x, total - x), (total - y, y)
    polygon([(0, 0), (total, 0), (0, total)], "#e8edf1")
    polygon([d, end_right, end_left], "#bddcea")
    drawing.add(Line(*point(0, total), *point(total, 0), strokeColor=axis))
    drawing.add(Line(*point(*end_left), *point(*end_right),
                     strokeColor=edge, strokeWidth=2.5))
    drawing.add(Line(*point(0, 0), *point(total + .5, 0), strokeColor=axis))
    drawing.add(Line(*point(0, 0), *point(0, total + .5), strokeColor=axis))
    for tick in range(total + 1):
        tx, base_y = point(tick, 0)
        base_x, ty = point(0, tick)
        drawing.add(String(tx, base_y - 16, str(tick), textAnchor="middle"))
        if tick > 0:
            drawing.add(String(base_x - 17, ty - 3, str(tick)))
    drawing.add(String(*point(total + .55, -.08), "u1"))
    drawing.add(String(*point(-.12, total + .65), "u2"))

    for position, color in [(d, "#99332c"), (solution, "#155f86")]:
        px, py = point(*map(float, position))
        drawing.add(Circle(px, py, 4, fillColor=HexColor(color),
                           strokeColor=None))
        drawing.add(String(px + 7, py + 7, str(tuple(map(str, position)))
                           .replace("'", ""), fillColor=HexColor(color)))
    legend = ["Feasible set", "Individually rational set",
              "Pareto frontier (blue segment)", "D = (1, 1): disagreement",
              "N = (4, 4): Nash solution"]
    for i, label in enumerate(legend):
        drawing.add(String(312, 226 - 22 * i, label, fillColor=axis))
    renderPDF.drawToFile(drawing, "bargaining.pdf")


total = 8
for d in [(1, 1), (2, 2), (3, 1)]:
    result = nash_bargaining(total, d)
    a, b = result
    product = (a - d[0]) * (b - d[1])
    print(f"M = {total}, d = {d}: решение ({a}, {b}), произведение {product}.")
    assert a + b == total and a >= d[0] and b >= d[1]
plot_bargaining(total, (1, 1), nash_bargaining(total, (1, 1)))
print("График сохранён в bargaining.pdf.")
