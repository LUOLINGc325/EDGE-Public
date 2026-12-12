#!/usr/bin/env python3
"""Exact finite checks for the root square-class diameter theorem.

This is a standard-library certificate checker, not an optimization oracle.
Its exhaustive corpus consists of all connected induced cube subgraphs on a
fixed labelled Q_4 containing the zero vertex; it is not all JIS graphs.
"""
from __future__ import annotations

from collections import defaultdict, deque
from itertools import combinations
from pathlib import Path
import json


class DSU:
    def __init__(self, n):
        self.p = list(range(n))

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.p[b] = a


def cube_graph(words):
    words = tuple(sorted(words))
    edges = [(i, j) for i, j in combinations(range(len(words)), 2)
             if (words[i] ^ words[j]).bit_count() == 1]
    return words, edges


def analyse(n, edges, root=0):
    """Check the graph condition and, when possible, its forced representation.

    OUTSIDE means that this chosen root does not provide the theorem's
    certificate.  OBSTRUCTED means the graph satisfies root coverage but its
    necessary forced cube representation fails; under coverage this rules out
    a Johnson representation.  ACCEPTED includes a concrete Johnson model.
    """
    edges = sorted({tuple(sorted(e)) for e in edges})
    assert all(0 <= u < v < n for u, v in edges)
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    reached = {root}
    todo = [root]
    while todo:
        u = todo.pop()
        for v in adj[u] - reached:
            reached.add(v)
            todo.append(v)
    if len(reached) != n:
        return {"status": "OUTSIDE", "reason": "disconnected"}
    if any(adj[u] & adj[v] for u, v in edges):
        return {"status": "OUTSIDE", "reason": "contains a triangle"}

    idx = {e: i for i, e in enumerate(edges)}
    dsu = DSU(len(edges))
    square_count = 0
    # Each induced square is processed twice, once per diagonal.
    for u, w in combinations(range(n), 2):
        if w in adj[u]:
            continue
        for v, z in combinations(sorted(adj[u] & adj[w]), 2):
            if z in adj[v]:
                continue
            square_count += 1
            dsu.union(idx[tuple(sorted((u, v)))],
                      idx[tuple(sorted((w, z)))])
            dsu.union(idx[tuple(sorted((v, w)))],
                      idx[tuple(sorted((z, u)))])
    roots = sorted({dsu.find(i) for i in range(len(edges))})
    classes = {p: j for j, p in enumerate(roots)}
    ec = {e: classes[dsu.find(i)] for e, i in idx.items()}
    at_root = defaultdict(list)
    for v in sorted(adj[root]):
        at_root[ec[tuple(sorted((root, v)))]].append(v)
    if len(at_root) != len(classes):
        return {"status": "OUTSIDE", "reason": "a square class misses the root",
                "classes": len(classes), "root_degree": len(adj[root])}
    if any(len(vs) != 1 for vs in at_root.values()):
        return {"status": "OBSTRUCTED",
                "reason": "one square class has two root edges"}

    words = [None] * n
    words[root] = 0
    queue = deque([root])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            expected = words[u] ^ (1 << ec[tuple(sorted((u, v)))])
            if words[v] is None:
                words[v] = expected
                queue.append(v)
            elif words[v] != expected:
                return {"status": "OBSTRUCTED",
                        "reason": "inconsistent square-class parity"}
    if len(set(words)) != n:
        return {"status": "OBSTRUCTED", "reason": "forced vertex collision"}
    if any(((words[u] ^ words[v]).bit_count() == 1) != (v in adj[u])
           for u, v in combinations(range(n), 2)):
        return {"status": "OBSTRUCTED",
                "reason": "forced cube image introduces an edge"}

    m = len(classes)
    sets = [tuple(2 * j + ((word >> j) & 1) for j in range(m))
            for word in words]
    pairs = 0
    diameter = 0
    for u, v in combinations(range(n), 2):
        dj = len(set(sets[u]) - set(sets[v]))
        h = (words[u] ^ words[v]).bit_count()
        assert dj == h and ((dj == 1) == (v in adj[u]))
        diameter = max(diameter, dj)
        pairs += 1
    return {"status": "ACCEPTED", "n": n, "m": len(edges),
            "classes": m, "root_degree": len(adj[root]),
            "squares": square_count // 2, "words": words, "sets": sets,
            "diameter": diameter, "pairs_checked": pairs}


def strongly_shattered(words, dimension):
    out = set()
    all_bits = (1 << dimension) - 1
    for variable in range(1 << dimension):
        tags = defaultdict(set)
        fixed = all_bits ^ variable
        for w in words:
            tags[w & fixed].add(w & variable)
        if any(len(patterns) == 1 << variable.bit_count()
               for patterns in tags.values()):
            out.add(variable)
    return out


def verify_counting(result, full_shattering=False):
    assert result["status"] == "ACCEPTED"
    words, m, n = result["words"], result["classes"], result["n"]
    present = set(words)
    pair_cubes = set()
    for i, j in combinations(range(m), 2):
        pair = (1 << i) | (1 << j)
        if any(w ^ (1 << i) in present and w ^ (1 << j) in present
               and w ^ pair in present for w in words):
            pair_cubes.add(pair)
    for u, v in combinations(words, 2):
        a, b = u & ~v, v & ~u
        for side in (a, b):
            bits = [j for j in range(m) if side >> j & 1]
            assert all((1 << i) | (1 << j) in pair_cubes
                       for i, j in combinations(bits, 2))
        ca, cb = a.bit_count(), b.bit_count()
        assert n >= 1 + m + ca * (ca - 1) // 2 + cb * (cb - 1) // 2
    d = result["diameter"]
    assert n >= 1 + (d + 1) ** 2 // 4
    if full_shattering:
        ss = strongly_shattered(words, m)
        assert len(ss) <= n
        assert 0 in ss
        assert all(1 << j in ss for j in range(m))
        assert pair_cubes <= ss
        return len(ss)
    return None


def L(d, shift=0):
    out = {(1 << t) - 1 for t in range(d + 1)}
    for j in range(d):
        for t in range(j):
            out.add(((1 << t) - 1) | (1 << j))
    return {word << shift for word in out}


def extremizer(order):
    assert order >= 2
    d = 0
    while 1 + (d + 2) ** 2 // 4 <= order:
        d += 1
    a, b = d // 2, d - d // 2
    words = L(a) | L(b, a)
    expected = 1 + (d + 1) ** 2 // 4
    assert len(words) == expected
    # Additional leaves are distinct fresh root coordinates.
    for j in range(order - len(words)):
        words.add(1 << (d + j))
    return words, d, a, b


def main():
    exhaustive = {"labelled_families": 0, "connected": 0, "accepted": 0,
                  "obstructed": 0, "pairs_checked": 0, "by_order": {}}
    for subset in range(1 << 15):
        family = {0} | {i + 1 for i in range(15) if subset >> i & 1}
        words, edges = cube_graph(family)
        r = analyse(len(words), edges)
        exhaustive["labelled_families"] += 1
        if r.get("reason") != "disconnected":
            exhaustive["connected"] += 1
        if r["status"] == "OBSTRUCTED":
            exhaustive["obstructed"] += 1
            raise AssertionError("an induced cube graph cannot be obstructed")
        if r["status"] != "ACCEPTED":
            continue
        verify_counting(r, full_shattering=True)
        exhaustive["accepted"] += 1
        exhaustive["pairs_checked"] += r["pairs_checked"]
        key = str(len(words))
        exhaustive["by_order"][key] = exhaustive["by_order"].get(key, 0) + 1

    l_checks = []
    for d in range(1, 17):
        words, edges = cube_graph(L(d))
        r = analyse(len(words), edges)
        verify_counting(r)
        assert r["diameter"] == d
        assert len(words) == 1 + d * (d + 1) // 2
        l_checks.append({"d": d, "n": len(words),
                         "classes": r["classes"], "squares": r["squares"]})

    extremal_checks = []
    samples = []
    for n in range(2, 101):
        family, d, a, b = extremizer(n)
        words, edges = cube_graph(family)
        r = analyse(len(words), edges)
        verify_counting(r)
        assert len(words) == n and r["diameter"] == d
        assert 1 + (d + 1) ** 2 // 4 <= n < 1 + (d + 2) ** 2 // 4
        extremal_checks.append({"n": n, "D": d, "a": a, "b": b,
                               "classes": r["classes"],
                               "pairs_checked": r["pairs_checked"]})
        if n in (3, 5, 7, 10, 13):
            samples.append({"order": n, "original_words": words,
                            "edges": edges, "certificate": r})

    boundary = {
        "P4_middle_root": analyse(4, [(0, 1), (1, 2), (2, 3)], root=1),
        "C6": analyse(6, [(i, (i + 1) % 6) for i in range(6)]),
        "K23": analyse(5, [(i, j) for i in range(2) for j in range(2, 5)]),
        "K3": analyse(3, [(0, 1), (0, 2), (1, 2)]),
    }
    assert boundary["P4_middle_root"]["status"] == "OUTSIDE"
    assert boundary["C6"]["status"] == "OUTSIDE"
    assert boundary["K23"]["status"] == "OBSTRUCTED"
    assert boundary["K3"]["status"] == "OUTSIDE"
    words, edges = cube_graph(set(range(16)) - {3, 15})
    nonisometric = analyse(len(words), edges)
    verify_counting(nonisometric, full_shattering=True)
    adj = [[] for _ in words]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    source, target = words.index(7), words.index(11)
    distances = {source: 0}
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if v not in distances:
                distances[v] = distances[u] + 1
                queue.append(v)
    image_distance = (nonisometric["words"][source]
                      ^ nonisometric["words"][target]).bit_count()
    assert nonisometric["classes"] == 4
    assert distances[target] == 4 and image_distance == 2
    nonisometric.update({
        "original_words": words, "edges": edges,
        "distinguished_original_words": [7, 11],
        "pair_graph_distance": distances[target],
        "pair_Johnson_distance": image_distance,
        "original_word_shortest_path": [7, 5, 1, 9, 11],
    })
    boundary["nonisometric_Q4_minus_12_and_1234"] = nonisometric
    data = {
        "scope": "Exact integer checks; no MILP and no general sqrt(n) assertion",
        "exhaustive_Q4_containing_zero": exhaustive,
        "L_d_checks": l_checks,
        "extremizers_every_n_2_to_100": extremal_checks,
        "literal_small_certificates": samples,
        "boundary_cases": boundary,
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({
        "output": str(target), "exhaustive": exhaustive,
        "L_checks": len(l_checks), "all_order_extremizers": len(extremal_checks),
        "boundary": {k: v["status"] for k, v in boundary.items()},
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()

