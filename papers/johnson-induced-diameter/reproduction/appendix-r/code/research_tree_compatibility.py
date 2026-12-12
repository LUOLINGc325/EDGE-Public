#!/usr/bin/env python3
"""Exact post-HOLD checks: old tree-extension benchmark and double-star compatibility.

All image sets are encoded as integer bit masks. The checker compares every
vertex pair with graph distances obtained independently by BFS. No numerical
tolerance and no external dependency is used.
"""

from collections import deque
from fractions import Fraction
import itertools
import json
from pathlib import Path
import sys


def prufer_tree(n, sequence):
    if n == 1:
        return []
    degree = [1]*n
    for v in sequence:
        degree[v] += 1
    edges = []
    for v in sequence:
        u = next(i for i in range(n) if degree[i] == 1)
        edges.append(tuple(sorted((u,v))))
        degree[u] -= 1
        degree[v] -= 1
    u,v = [i for i in range(n) if degree[i] == 1]
    edges.append(tuple(sorted((u,v))))
    return sorted(edges)


def adjacency(n, edges):
    adj = [[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def all_distances(adj):
    answer = []
    for root in range(len(adj)):
        distance = [-1]*len(adj)
        distance[root] = 0
        q = deque([root])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if distance[v] < 0:
                    distance[v] = distance[u]+1
                    q.append(v)
        assert -1 not in distance
        answer.append(distance)
    return answer


def tree_extension(n, edges, x, y):
    adj = adjacency(n,edges)
    parent = [-1]*n
    parent[x] = x
    queue = deque([x])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if parent[v] < 0:
                parent[v] = u
                queue.append(v)
    path = [y]
    while path[-1] != x:
        path.append(parent[path[-1]])
    path.reverse()
    path_edges = {tuple(sorted(e)) for e in zip(path,path[1:])}
    off = [e for e in edges if e not in path_edges]
    slot = {e:i for i,e in enumerate(off)}
    projection = [-1]*n
    bits = [0]*n
    queue = deque(path)
    for i,u in enumerate(path):
        projection[u] = i
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if projection[v] < 0:
                projection[v] = projection[u]
                bits[v] = bits[u] ^ (1 << slot[tuple(sorted((u,v)))])
                queue.append(v)
    offset = len(path)+1
    images = []
    for u in range(n):
        image = (1 << projection[u]) | (1 << (projection[u]+1))
        for j in range(len(off)):
            image |= 1 << (offset+2*j+((bits[u] >> j)&1))
        images.append(image)
    return images,projection,bits


def tree_checks():
    counts = {'labelled_trees':0,'target_pairs_with_diagonal':0,
              'all_pair_inducedness_checks':0,'full_distance_formula_checks':0}
    by_size = []
    for n in range(1,7):
        tree_count = 0
        sequences = [()] if n == 1 else itertools.product(range(n),repeat=n-2)
        for seq in sequences:
            edges = prufer_tree(n,seq)
            ds = all_distances(adjacency(n,edges))
            counts['labelled_trees'] += 1
            tree_count += 1
            for x,y in itertools.combinations_with_replacement(range(n),2):
                images,projection,bits = tree_extension(n,edges,x,y)
                assert len(set(images)) == n
                assert len({z.bit_count() for z in images}) == 1
                assert (images[x] & ~images[y]).bit_count() == min(ds[x][y],2)
                counts['target_pairs_with_diagonal'] += 1
                for u in range(n):
                    for v in range(u):
                        dist = (images[u] & ~images[v]).bit_count()
                        assert (dist == 1) == (ds[u][v] == 1)
                        assert dist > 0
                        counts['all_pair_inducedness_checks'] += 1
                        formula = min(abs(projection[u]-projection[v]),2)+(bits[u]^bits[v]).bit_count()
                        assert dist == formula
                        counts['full_distance_formula_checks'] += 1
        by_size.append({'vertices':n,'labelled_trees':tree_count})
    return counts,by_size


def partial_injections(domain, codomain):
    for a in itertools.product(range(-1,codomain),repeat=domain):
        used = [v for v in a if v >= 0]
        if len(used) == len(set(used)):
            yield a


def double_star_graph(p,q):
    return [(0,1)]+[(0,2+i) for i in range(p)]+[(1,2+p+j) for j in range(q)]


def double_star_images(p,q,alpha,beta):
    # Symbols 0,1 are a,b.  Each pair (c_i,d_i) gets its own two symbols.
    cs = [2+2*i for i in range(p)]
    ds = [3+2*i for i in range(p)]
    fresh = 2+2*p
    es,fs = [],[]
    for j in range(q):
        if alpha[j] >= 0:
            es.append(cs[alpha[j]])
        else:
            es.append(fresh); fresh += 1
        if beta[j] >= 0:
            fs.append(ds[beta[j]])
        else:
            fs.append(fresh); fresh += 1
    base = 1 | sum(1 << v for v in cs) | sum(1 << es[j] for j in range(q) if alpha[j] < 0)
    other = (base & ~1) | 2
    images = [base,other]
    images += [(base & ~(1 << c)) | (1 << d) for c,d in zip(cs,ds)]
    images += [(other & ~(1 << e)) | (1 << f) for e,f in zip(es,fs)]
    return images,cs,ds,es,fs


def double_star_checks():
    counts = {'normal_forms':0,'legal_forms':0,'illegal_forms':0,
              'all_pair_checks':0,'cross_leaf_formula_checks':0,
              'exact_optima_checked':0}
    cases = []
    for p,q in itertools.product(range(1,5),repeat=2):
        n = 2+p+q
        distances = all_distances(adjacency(n,double_star_graph(p,q)))
        injections = list(partial_injections(q,p))
        optimum = None
        compatible = 0
        for alpha,beta in itertools.product(injections,repeat=2):
            images,cs,ds,es,fs = double_star_images(p,q,alpha,beta)
            assert len(set(images)) == n
            assert len({x.bit_count() for x in images}) == 1
            valid = True
            ratio = Fraction(1)
            for u in range(n):
                for v in range(u):
                    d = (images[u] & ~images[v]).bit_count()
                    if (d == 1) != (distances[u][v] == 1):
                        valid = False
                    ratio = max(ratio,Fraction(d,min(distances[u][v],2)))
                    counts['all_pair_checks'] += 1
            for i in range(p):
                for j in range(q):
                    d = (images[2+i] & ~images[2+p+j]).bit_count()
                    assert d == 3-(cs[i] == es[j])-(ds[i] == fs[j])
                    counts['cross_leaf_formula_checks'] += 1
            predicted_legal = not any(a == b and a >= 0 for a,b in zip(alpha,beta))
            assert valid == predicted_legal
            counts['normal_forms'] += 1
            if valid:
                counts['legal_forms'] += 1
                optimum = ratio if optimum is None else min(optimum,ratio)
                matching_cover = all((alpha[j] == i)+(beta[j] == i) == 1
                                     for i in range(p) for j in range(q))
                assert (ratio == 1) == matching_cover
                if ratio == 1:
                    compatible += 1
            else:
                counts['illegal_forms'] += 1
        predicted = Fraction(1) if max(p,q) <= 2 else Fraction(3,2)
        assert optimum == predicted
        counts['exact_optima_checked'] += 1
        cases.append({'p':p,'q':q,'normal_forms':len(injections)**2,
                      'compatible_normal_forms':compatible,
                      'minimum_joint_pointwise_ratio':[optimum.numerator,optimum.denominator]})
    return counts,cases


def small_witnesses():
    images = [{1,2,3},{2,3,4},{1,3,5},{1,2,6},{3,4,6},{2,4,5}]
    outputs = []
    for p,q in itertools.product((1,2),repeat=2):
        keep = [0,1]+list(range(2,2+p))+list(range(4,4+q))
        sets = [images[i] for i in keep]
        ds = all_distances(adjacency(len(keep),double_star_graph(p,q)))
        for u in range(len(keep)):
            for v in range(u):
                assert len(sets[u]-sets[v]) == min(ds[u][v],2)
        outputs.append({'p':p,'q':q,'rank':3,'universe_size':6,
                        'images_in_order_centers_left_leaves_right_leaves':list(map(sorted,sets))})
    return outputs


def main():
    tc,ts = tree_checks()
    dc,ds = double_star_checks()
    result = {'schema':'post-hold-tree-double-star-exact-checks-v1',
              'arithmetic':'integer finite-set encodings and Fraction; no tolerances',
              'chronology':'targeted supplement after first full-draft actual-value HOLD',
              'tree_result_provenance':'direct consequence of Naimi-Shaw 2012 Proposition 4 and degree-one construction in Proposition 5; not new tool',
              'tree_counts':tc,'tree_cases':ts,
              'double_star_counts':dc,'double_star_cases':ds,
              'boundary_witnesses':small_witnesses(),
              'limits':'finite diagnostics do not replace the written all-parameter proof, novelty assessment, or Lean verification'}
    dest = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent.parent/'results'/'research_tree_compatibility.json'
    dest.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'output':str(dest),'tree_counts':tc,'double_star_counts':dc},ensure_ascii=False))


if __name__ == '__main__':
    main()
