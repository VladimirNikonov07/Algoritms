from collections import Counter
from heapq import heappush, heappop
from math import inf, factorial


def degrees(vertices,edges):
    d = dict.fromkeys(vertices,0)
    for u,v,w in edges:
        d[u] += 1
        d[v] += 1
    return d


def fleury(vertices,edges):
    d = degrees(vertices,edges)
    odd = [v for v in vertices if d[v]%2]
    if len(odd) not in (0,2):
        return []
    # Номера рёбер позволяют отличать параллельные рёбра.
    remaining = set(range(len(edges)))
    u = odd[0] if odd else next(v for v in vertices if d[v])
    route = [u]
    def incident(v):
        return [i for i in sorted(remaining) if v in edges[i][:2]]
    def other(i,v):
        a,b,_ = edges[i]
        return b if a==v else a
    def bridge(i,v):
        remaining.remove(i)
        seen, stack = {v}, [v]
        while stack:
            a = stack.pop()
            for j in incident(a):
                b = other(j,a)
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
        remaining.add(i)
        return other(i,v) not in seen
    while remaining:
        options = incident(u)
        if not options:
            return []
        i = next((i for i in options if not bridge(i,u)),options[0])
        remaining.remove(i)
        u = other(i,u)
        route.append(u)
    return route


def verify(route,edges):
    return Counter(tuple(sorted((u,v))) for u,v in zip(route,route[1:])) == \
           Counter(tuple(sorted((u,v))) for u,v,w in edges)


def task1():
    edges = [(u,v,1) for u,v in ['AB','AC','AD','BC','BE','CD','CE',
                                 'CF','DF','EF','EG','FG']]
    d = degrees('ABCDEFG',edges)
    print('Degrees:',d)
    odd = [v for v in d if d[v]%2]
    print('Odd:',odd,'\nNeither Eulerian nor semi-Eulerian')
    assert not fleury('ABCDEFG',edges)
    print('No route using each edge exactly once.')


def shortest(vertices,edges,start,end):
    d,prev = dict.fromkeys(vertices,inf),{}
    d[start] = 0
    q = [(0,start)]
    while q:
        cost,u = heappop(q)
        if cost != d[u]:
            continue
        for a,b,w in edges:
            if u not in (a,b):
                continue
            v = b if u==a else a
            if cost+w < d[v]:
                d[v],prev[v] = cost+w,u
                heappush(q,(d[v],v))
    path = [end]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return d[end],path[::-1]


def matchings(odd):
    if not odd:
        yield []
    else:
        a = odd[0]
        for b in odd[1:]:
            for rest in matchings([v for v in odd if v not in (a,b)]):
                yield [(a,b)]+rest


def task2():
    vertices = 'ABCDEFG'
    edges = [('A','B',6),('A','C',3),('A','D',8),('B','D',5),('B','E',4),
             ('C','D',2),('C','F',7),('D','E',3),('D','F',6),
             ('E','F',4),('E','G',5),('F','G',2)]
    d = degrees(vertices,edges)
    odd = [v for v in d if d[v]%2]
    print('Odd:',odd)
    paths = {(a,b):shortest(vertices,edges,a,b) for i,a in enumerate(odd)
             for b in odd[i+1:]}
    print('Distances:',{a:p[0] for a,p in paths.items()})
    options = list(matchings(odd))
    cost = lambda m:sum(paths[p][0] for p in m)
    for m in options:
        print('Matching:',m,'cost:',cost(m))
    best = min(options,key=cost)
    augmented = edges[:]
    weights = {frozenset((u,v)):w for u,v,w in edges}
    for p in best:
        route = paths[p][1]
        for u,v in zip(route,route[1:]):
            augmented.append((u,v,weights[frozenset((u,v))]))
    route = fleury(vertices,augmented)
    base = sum(w for u,v,w in edges)
    print('Best:',best,'\nRoute:',' -> '.join(route))
    print('Length:',base,'+',cost(best),'=',base+cost(best))
    assert verify(route,augmented) and route[0]==route[-1]
    assert sum(weights[frozenset((u,v))] for u,v in zip(route,route[1:])) == base+cost(best)
    print('Verified: every augmented edge used once.')


def task3():
    vertices = 'ABCDEF'
    edges = [(u,v,1) for u,v in ['AB','AC','AF','BC','BD','CD','CE','DE','DF','EF']]
    adj = {v:[] for v in vertices}
    for u,v,w in edges:
        adj[u].append(v)
        adj[v].append(u)
    def backtrack(path):
        if len(path)==len(vertices):
            return path+[path[0]] if path[0] in adj[path[-1]] else None
        for v in sorted(adj[path[-1]]):
            if v not in path:
                result = backtrack(path+[v])
                if result:
                    return result
        return None
    d = degrees(vertices,edges)
    route = backtrack(['A'])
    print('Degrees:',d,'\nDirac:',min(d.values())>=len(vertices)/2)
    print('Hamilton cycle:',' -> '.join(route))
    print('Symmetric permutations:',factorial(len(vertices)-1)//2)
    assert len(set(route[:-1]))==len(vertices) and route[0]==route[-1]


if __name__ == '__main__':
    for i,task in enumerate((task1,task2,task3),1):
        print(f'\nTask {i}')
        task()
