from math import inf, log, prod


def bellman_ford(vertices, edges, start=None):
    # При start=None все вершины достижимы из фиктивного источника.
    d = dict.fromkeys(vertices, 0 if start is None else inf)
    if start is not None:
        d[start] = 0
    prev = {}
    for _ in vertices:
        last = None
        for u, v, w in edges:
            if d[u] + w < d[v] - 1e-12:
                d[v], prev[v], last = d[u] + w, u, v
        if last is None:
            return d, prev, []
    # Последняя релаксация доказывает наличие отрицательного цикла.
    for _ in vertices:
        last = prev[last]
    cycle = [last]
    v = prev[last]
    while v != last:
        cycle.append(v)
        v = prev[v]
    return d, prev, (cycle + [last])[::-1]


def path(prev, end):
    result = [end]
    while end in prev:
        end = prev[end]
        result.append(end)
    return result[::-1]


def floyd(vertices, edges):
    d = {u: {v: 0 if u == v else inf for v in vertices} for u in vertices}
    for u, v, w in edges:
        d[u][v] = min(d[u][v], w)
    print('Adjacency:')
    for u in vertices:
        print(u, list(d[u].values()))
    # k — разрешённая промежуточная вершина.
    for k in vertices:
        for u in vertices:
            for v in vertices:
                d[u][v] = min(d[u][v], d[u][k] + d[k][v])
    return d


def task1():
    edges = [('S','A',4),('S','B',3),('A','B',-2),('A','C',7),
             ('B','C',5),('B','D',8),('C','D',-1),('C','T',6),('D','T',3)]
    d, prev, cycle = bellman_ford('SABCDT', edges, 'S')
    print('Distances:', d, '\nPath:', ' -> '.join(path(prev, 'T')))
    print('Negative cycle:', bool(cycle))
    assert list(d.values()) == [0,4,2,7,6,9] and not cycle


def task2():
    # На рисунке две дуги 2<->4, но подписан один вес -2.
    # Принимаем общий вес; результат зависит от этого допущения.
    edges = [(1,2,5),(1,3,10),(2,3,3),(2,4,-2),(4,2,-2),
             (3,4,2),(3,5,7),(4,5,4),(5,1,12)]
    vertices = list(range(1,6))
    d = floyd(vertices, edges)
    print('Floyd matrix (before marking -inf):')
    for u in vertices:
        print(u, list(d[u].values()))
    bad = [u for u in vertices if d[u][u] < 0]
    _, _, cycle = bellman_ford(vertices, edges)
    print('Negative cycle:', cycle)
    print('Actual distances:')
    for u in vertices:
        print(u, [-inf if any(d[u][k] < inf and d[k][v] < inf for k in bad)
                  else d[u][v] for v in vertices])
    assert bad and cycle


def task3():
    rates = {('USD','EUR'):0.85,('EUR','GBP'):1.15,('GBP','USD'):1.05,
             ('USD','JPY'):145,('JPY','GBP'):0.0075}
    edges = [(u,v,-log(r)) for (u,v),r in rates.items()]
    _, _, cycle = bellman_ford(['USD','EUR','GBP','JPY'], edges)
    if not cycle:
        print('No arbitrage')
        return
    # Начинаем найденный цикл с USD.
    ring = cycle[:-1]
    i = ring.index('USD')
    ring = ring[i:] + ring[:i]
    cycle = ring + [ring[0]]
    factor = prod(rates[u,v] for u,v in zip(cycle,cycle[1:]))
    print('Cycle:', ' -> '.join(cycle), '\nFactor:', factor)
    print(f'Final: {1000*factor:.3f}; profit: {1000*(factor-1):.3f} USD')
    assert factor > 1


if __name__ == '__main__':
    for i, task in enumerate((task1, task2, task3), 1):
        print(f'\nTask {i}')
        task()
