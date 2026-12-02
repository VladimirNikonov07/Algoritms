from heapq import heappush, heappop
from math import inf, hypot


def graph(edges):
    adj = {}
    for u,v,w in edges:
        adj.setdefault(u, []).append((v,w))
        adj.setdefault(v, []).append((u,w))
    return adj


def astar(adj, start, goal, h):
    # В очереди храним f, g и вершину; устаревшие записи пропускаем.
    queue = [(h(start),0,start)]
    g, prev, seen = {start:0}, {}, []
    while queue:
        _, cost, u = heappop(queue)
        if cost != g[u]:
            continue
        seen.append(u)
        if u == goal:
            route = [u]
            while u in prev:
                u = prev[u]
                route.append(u)
            return route[::-1], cost, seen
        for v,w in adj[u]:
            new = cost + w
            if new < g.get(v, inf):
                g[v], prev[v] = new, u
                heappush(queue, (new+h(v),new,v))
    return [], inf, seen


def compare(adj, start, goal, h):
    a = astar(adj,start,goal,h)
    d = astar(adj,start,goal,lambda v:0)
    for name,(route,cost,seen) in [('A*',a),('Dijkstra',d)]:
        print(name, 'path:', route, '\nCost:', cost, 'expanded:', len(seen))
        if isinstance(start,str):
            print('Order:', seen)
    return a,d


def check_h(adj, goal, h):
    # Сравниваем оценку с точным расстоянием до цели.
    for v in sorted(adj):
        real = astar(adj,v,goal,lambda u:0)[1]
        print(v, 'h=',h(v),'d=',real,'OK' if h(v)<=real else 'OVER')


def task1():
    adj = graph([('A','B',3),('A','C',5),('B','E',7),('B','D',4),
                 ('C','D',2),('C','F',6),('D','E',3),('D','G',8),
                 ('E','H',5),('H','G',2),('H','T',6),('G','T',7),('F','G',4)])
    # Условные координаты по расположению вершин на рисунке.
    p = dict(A=(0,2),B=(1,1),C=(1,4),D=(2,2),E=(2,0),
             F=(2,5),G=(3,3),H=(3,0),T=(4,1))
    h = lambda v: abs(p[v][0]-4)+abs(p[v][1]-1)
    check_h(adj,'T',h)
    a,d = compare(adj,'A','T',h)
    assert a[1] == d[1] == 21


def task2():
    grid = ['S..#....','.#.#.##.','.#....#.','.####.#.',
            '....#...','###.###.','........','.#####.G']
    adj = {}
    for r in range(8):
        for c in range(8):
            if grid[r][c] == '#':
                continue
            adj[r,c] = [((r+dr,c+dc),1) for dr,dc in
                        [(1,0),(-1,0),(0,1),(0,-1)]
                        if 0<=r+dr<8 and 0<=c+dc<8 and grid[r+dr][c+dc]!='#']
    s,t = (0,0),(7,7)
    for name,h in [('Manhattan',lambda v:abs(v[0]-7)+abs(v[1]-7)),
                   ('Euclidean',lambda v:hypot(v[0]-7,v[1]-7)),
                   ('Dijkstra',lambda v:0)]:
        route,cost,seen = astar(adj,s,t,h)
        print(name, 'length:',cost,'expanded:',len(seen))
        for r,row in enumerate(grid):
            print(''.join('*' if (r,c) in route and x=='.' else x
                          for c,x in enumerate(row)))
        assert cost == 14


def task3():
    adj = graph([('A','B',2),('A','C',4),('B','D',5),('C','D',1),
                 ('C','E',7),('D','F',3),('E','F',2),('E','G',6),
                 ('F','H',4),('G','H',3),('H','T',5)])
    h = dict(A=8,B=7,C=6,D=5,E=4,F=3,G=3,H=2,T=0)
    check_h(adj,'T',h.__getitem__)
    a,d = compare(adj,'A','T',h.__getitem__)
    assert a[1] == d[1] == 17


if __name__ == '__main__':
    for i, task in enumerate((task1,task2,task3),1):
        print(f'\nTask {i}')
        task()
