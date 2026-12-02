from collections import Counter
from heapq import heappush, heappop
from math import log2


class DSU:
    def __init__(self, vertices):
        self.p = {v:v for v in vertices}
        self.rank = dict.fromkeys(vertices,0)

    def find(self,v):
        if self.p[v] != v:
            self.p[v] = self.find(self.p[v])
        return self.p[v]

    def union(self,u,v):
        u,v = self.find(u),self.find(v)
        if u == v:
            return False
        if self.rank[u] < self.rank[v]:
            u,v = v,u
        self.p[v] = u
        if self.rank[u] == self.rank[v]:
            self.rank[u] += 1
        return True


def kruskal(vertices,edges):
    dsu = DSU(vertices)
    # Рёбра в порядке возрастания веса.
    return [(u,v,w) for u,v,w in sorted(edges,key=lambda e:e[2])
            if dsu.union(u,v)]


def prim(vertices,edges,start):
    adj = {v:[] for v in vertices}
    for u,v,w in edges:
        adj[u].append((w,u,v))
        adj[v].append((w,v,u))
    seen, queue, mst = {start}, [], []
    for e in adj[start]:
        heappush(queue,e)
    while queue and len(seen)<len(vertices):
        w,u,v = heappop(queue)
        if v in seen:
            continue
        seen.add(v)
        mst.append((u,v,w))
        for e in adj[v]:
            if e[2] not in seen:
                heappush(queue,e)
    return mst


def total(tree):
    return sum(w for u,v,w in tree)


def show(name,tree):
    print(name, 'weight:',total(tree))
    print(', '.join(f'{u}-{v}:{w}' for u,v,w in tree))


def cut(vertices,edges,mst,e):
    # Удаляем ребро остова и находим одну компоненту.
    a,b,w = e
    dsu = DSU(vertices)
    for u,v,c in mst:
        if (u,v,c) != e:
            dsu.union(u,v)
    left = {v for v in vertices if dsu.find(v)==dsu.find(a)}
    crossing = [c for u,v,c in edges if (u in left)!=(v in left)]
    print(f'{a}-{b}: S={sorted(left)}; min={min(crossing)}; w={w}')
    assert min(crossing)==w


def both(vertices,edges):
    k,p = kruskal(vertices,edges),prim(vertices,edges,vertices[0])
    show('Kruskal',k)
    show('Prim',p)
    assert len(k)==len(p)==len(vertices)-1 and total(k)==total(p)
    return k


def task1():
    # У пересекающихся B-F и D-E общая видимая подпись 5.
    edges = [('A','B',6),('A','C',4),('A','D',8),('B','C',2),
             ('B','E',7),('B','F',5),('C','D',3),('D','E',5),
             ('D','F',5),('D','G',6),('E','F',4),('E','H',3),
             ('F','G',2),('F','H',8),('G','H',5)]
    k = both('ABCDEFGH',edges)
    cut('ABCDEFGH',edges,k,k[0])


def task2():
    edges = [('SPb','NNovgorod',1200),('SPb','Moscow',650),
             ('Moscow','NNovgorod',400),('Moscow','Kazan',800),
             ('NNovgorod','Kazan',400),('Kazan','Ufa',500),
             ('Ufa','Ekaterinburg',550),('Ekaterinburg','Tyumen',350),
             ('Kazan','Samara',450),('Ufa','Samara',450),
             ('Moscow','Rostov',1100),('Rostov','Samara',900),
             ('Samara','Volgograd',850),('Rostov','Volgograd',400),
             ('Rostov','Krasnodar',250)]
    vertices = sorted({v for u,v,w in edges}|{u for u,v,w in edges})
    k = kruskal(vertices,edges)
    show('Original',k)
    degree = Counter(v for u,v,w in k for v in (u,v))
    print('Central:',[v for v in degree if degree[v]==max(degree.values())],
          'degree:',max(degree.values()))
    new = kruskal(vertices,edges+[('Moscow','Kazan',500)])
    show('New road',new)
    assert len(k)==len(new)==10 and total(k)==total(new)


def task3():
    # У пересечения 2-6 и 3-5 общая видимая подпись 2.
    edges = [(1,2,7),(1,3,4),(1,4,9),(2,3,6),(2,5,3),(2,6,2),
             (3,4,5),(3,5,2),(4,6,7),(4,7,5),(5,6,4),(5,8,6),
             (6,7,3),(6,8,5),(7,8,2)]
    vertices = list(range(1,9))
    k = both(vertices,edges)
    for e in k:
        cut(vertices,edges,k,e)
    print(f'E log2 E = {15*log2(15):.2f}; E log2 V = {15*log2(8):.2f}')


if __name__ == '__main__':
    for i,task in enumerate((task1,task2,task3),1):
        print(f'\nTask {i}')
        task()
