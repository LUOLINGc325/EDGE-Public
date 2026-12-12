#!/usr/bin/env python3
"""Exact finite diagnostics for the median rank theorem; no theorem proving claim."""
from collections import deque
from itertools import combinations, product
from pathlib import Path
import hashlib
import json
import random


def graph_distances(adj):
    n = len(adj)
    dist = []
    for root in range(n):
        row = [-1] * n
        row[root] = 0
        q = deque([root])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if row[y] < 0:
                    row[y] = row[x] + 1
                    q.append(y)
        if -1 in row:
            return None
        dist.append(row)
    return dist


def median_distances(adj):
    d = graph_distances(adj)
    if d is None:
        return None
    n = len(adj)
    for x, y, z in combinations(range(n), 3):
        count = sum(
            d[x][a] + d[a][y] == d[x][y]
            and d[y][a] + d[a][z] == d[y][z]
            and d[z][a] + d[a][x] == d[z][x]
            for a in range(n)
        )
        if count != 1:
            return None
    return d


def contact_graph(adj):
    edges = [(x, y) for x in range(len(adj)) for y in sorted(adj[x]) if x < y]
    edge_id = {e: i for i, e in enumerate(edges)}
    parent = list(range(len(edges)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def unite(x, y):
        parent[find(x)] = find(y)

    def eid(x, y):
        return edge_id[tuple(sorted((x, y)))]

    for x in range(len(adj)):
        for y, z in combinations(sorted(adj[x]), 2):
            for w in adj[y] & adj[z]:
                if w != x:
                    unite(eid(x, y), eid(z, w))
                    unite(eid(x, z), eid(y, w))
    roots = sorted({find(i) for i in range(len(edges))})
    ids = {r: i for i, r in enumerate(roots)}
    classes = [ids[find(i)] for i in range(len(edges))]
    contact = [set() for _ in roots]
    for x in range(len(adj)):
        incident = [classes[eid(x, y)] for y in adj[x]]
        assert len(incident) == len(set(incident)), "self-contact in a tested median graph"
        for a, b in combinations(incident, 2):
            contact[a].add(b)
            contact[b].add(a)
    return edges, classes, contact


def chromatic_colouring(adj):
    n = len(adj)
    if n == 0:
        return []
    order = sorted(range(n), key=lambda x: (-len(adj[x]), x))
    for q in range(1, n + 1):
        colours = [-1] * n

        def rec(position, used):
            if position == n:
                return True
            x = order[position]
            forbidden = {colours[y] for y in adj[x]}
            for colour in range(min(q, used + 1)):
                if colour not in forbidden:
                    colours[x] = colour
                    if rec(position + 1, max(used, colour + 1)):
                        return True
            colours[x] = -1
            return False

        if rec(0, 0):
            return colours
    raise AssertionError("finite graph was not coloured")


def component_embedding(adj, edges, classes, colours):
    q = max(colours, default=-1) + 1
    edge_colour = {e: colours[c] for e, c in zip(edges, classes)}
    coordinates = [[] for _ in adj]
    for colour in range(q):
        component = [-1] * len(adj)
        component_id = 0
        for start in range(len(adj)):
            if component[start] >= 0:
                continue
            component[start] = component_id
            queue = deque([start])
            while queue:
                x = queue.popleft()
                for y in adj[x]:
                    if edge_colour[tuple(sorted((x, y)))] == colour:
                        continue
                    if component[y] < 0:
                        component[y] = component_id
                        queue.append(y)
            component_id += 1
        for v in range(len(adj)):
            coordinates[v].append(component[v])
    sets = [frozenset(enumerate(row)) for row in coordinates]
    assert len(set(sets)) == len(adj)
    checked = 0
    for x, y in combinations(range(len(adj)), 2):
        h = sum(a != b for a, b in zip(coordinates[x], coordinates[y]))
        j = len(sets[x] - sets[y])
        assert h == j
        assert (h == 1) == (y in adj[x])
        checked += 1
    return sets, checked


def transported_colours(adj, sets):
    """Propagate a chosen initial assignment and compare all non-tree edges."""
    root_order = sorted(sets[0], key=repr)
    assignments = [None] * len(adj)
    assignments[0] = tuple(root_order)
    queue = deque([0])
    while queue:
        x = queue.popleft()
        for y in adj[x]:
            removed, = sets[x] - sets[y]
            added, = sets[y] - sets[x]
            nxt = tuple(added if s == removed else s for s in assignments[x])
            if assignments[y] is None:
                assignments[y] = nxt
                queue.append(y)
            elif assignments[y] != nxt:
                return None
    return assignments


def induced_graph(sets, distance):
    return [
        {j for j in range(len(sets)) if j != i and distance(sets[i], sets[j]) == 1}
        for i in range(len(sets))
    ]


def check_case(adj, actual_sets=None):
    if median_distances(adj) is None:
        return None
    edges, classes, contact = contact_graph(adj)
    colours = chromatic_colouring(contact)
    sets, pairs = component_embedding(adj, edges, classes, colours)
    labelled = transported_colours(adj, sets)
    assert labelled is not None
    if actual_sets is not None:
        assert transported_colours(adj, actual_sets) is not None
        assert max(colours, default=-1) + 1 <= len(actual_sets[0])
        universe = set().union(*actual_sets)
        assert max(colours, default=-1) + 1 <= len(universe) - len(actual_sets[0]) or len(adj) == 1
    return {"vertices": len(adj), "edges": len(edges), "hyperplanes": len(contact),
            "contact_chromatic": max(colours, default=-1) + 1, "pair_checks": pairs}


def main():
    results = []
    counts = {}
    cube = list(range(8))
    for mask in range(1, 1 << 8):
        vertices = [x for x in cube if mask >> x & 1]
        adj = induced_graph(vertices, lambda x, y: (x ^ y).bit_count())
        r = check_case(adj)
        if r is not None:
            results.append({"family": "all_induced_subsets_Q3", "mask": mask, **r})
    counts["Q3_candidate_subsets"] = (1 << 8) - 1

    host = [frozenset(x) for x in combinations(range(5), 2)]
    for mask in range(1, 1 << len(host)):
        sets = [s for i, s in enumerate(host) if mask >> i & 1]
        adj = induced_graph(sets, lambda x, y: len(x - y))
        r = check_case(adj, sets)
        if r is not None:
            results.append({"family": "all_induced_subsets_J5_2", "mask": mask, **r})
    counts["J5_2_candidate_subsets"] = (1 << len(host)) - 1

    rng = random.Random(20261130)
    host3 = [frozenset(x) for x in combinations(range(6), 3)]
    for trial in range(600):
        sets = rng.sample(host3, rng.randint(2, 9))
        adj = induced_graph(sets, lambda x, y: len(x - y))
        r = check_case(adj, sets)
        if r is not None:
            results.append({"family": "seeded_induced_subsets_J6_3", "trial": trial, **r})
    counts["J6_3_seeded_candidates"] = 600

    for dimensions in [(4, 4), (2, 3, 4), (2, 2, 2, 2)]:
        vertices = list(product(*(range(d) for d in dimensions)))
        adj = [
            {j for j, y in enumerate(vertices) if sum(abs(a - b) for a, b in zip(x, y)) == 1}
            for x in vertices
        ]
        r = check_case(adj)
        assert r is not None
        results.append({"family": "grid", "dimensions": dimensions, **r})

    c5 = [frozenset((i, (i + 1) % 5)) for i in range(5)]
    c5_adj = induced_graph(c5, lambda x, y: len(x - y))
    assert all(len(a) == 2 for a in c5_adj)
    assert transported_colours(c5_adj, c5) is None
    counts["nontrivial_C5_holonomy_detected"] = True
    counts["median_cases_checked"] = len(results)
    counts["exact_pair_checks"] = sum(r["pair_checks"] for r in results)
    counts["family_counts"] = {name: sum(r["family"] == name for r in results)
                              for name in sorted({r["family"] for r in results})}
    output = {"status": "PASS", "arithmetic": "integer and finite sets only",
              "scope": "finite diagnostic evidence, not a proof or Lean validation",
              "seed": 20261130, "summary": counts, "cases": results,
              "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    path = Path(__file__).resolve().parents[1] / "results" / "median_rank_checks.json"
    path.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(counts, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
