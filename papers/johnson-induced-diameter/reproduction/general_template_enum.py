"""Exact finite enumeration for the rooted-claw Johnson diameter-two template.

All comparisons use finite sets and integer arithmetic. The finite enumeration
does not prove completeness of the normal form; that is a separate argument.
"""
import itertools
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
A = (0, 1, 2)
B = (3, 4, 5)
W, Z = 6, 7
labels = ["r", "n0", "n1", "n2"]
sets = [frozenset((W, *A))]
sets += [frozenset(({W, *A} - {A[i]}) | {B[i]}) for i in range(3)]
for i in range(3):
    for k in range(3):
        if i != k:
            labels.append(f"U{i}{k}")
            sets.append(frozenset((W, B[i], A[k], B[k])))
for k in range(3):
    labels.append(f"A{k}")
    sets.append(frozenset((W, A[k], B[k], Z)))
for k in range(3):
    labels.append(f"B{k}")
    sets.append(frozenset(x for i in range(3) if i != k for x in (A[i], B[i])))

assert len(labels) == len(sets) == 16
assert len(set(sets)) == 16
dist = [[len(x - y) for y in sets] for x in sets]


def connected(adj):
    seen, todo = {0}, [0]
    while todo:
        v = todo.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                todo.append(w)
    return len(seen) == len(adj)


def canonical_graph(adj):
    """Isomorphism-invariant individualization/refinement canonical code."""
    n = len(adj)
    degree_groups = {}
    for i, ns in enumerate(adj):
        degree_groups.setdefault(len(ns), []).append(i)
    initial = tuple(tuple(degree_groups[d]) for d in sorted(degree_groups))

    def refine(partition):
        while True:
            newer = []
            for cell in partition:
                groups = {}
                for v in cell:
                    signature = tuple(sum(w in adj[v] for w in c) for c in partition)
                    groups.setdefault(signature, []).append(v)
                newer.extend(tuple(groups[s]) for s in sorted(groups))
            newer = tuple(newer)
            if newer == partition:
                return partition
            partition = newer

    def recurse(partition):
        p = refine(partition)
        candidates = [(len(c), i) for i, c in enumerate(p) if len(c) > 1]
        if not candidates:
            order = [c[0] for c in p]
            return ''.join('1' if order[j] in adj[order[i]] else '0'
                           for i in range(n) for j in range(i + 1, n))
        _, ind = min(candidates)
        cell = p[ind]
        return min(recurse(p[:ind] + ((v,), tuple(w for w in cell if w != v)) + p[ind + 1:])
                   for v in cell)
    return f"{n}:" + recurse(initial)


records, rejected_distance, rejected_triangle, rejected_disconnected = [], 0, 0, 0
for mask in range(1 << 12):
    chosen = list(range(4)) + [4 + i for i in range(12) if mask & (1 << i)]
    if any(dist[i][j] > 2 for i, j in itertools.combinations(chosen, 2)):
        rejected_distance += 1
        continue
    adj = [{j for j, b in enumerate(chosen) if dist[a][b] == 1}
           for a in chosen]
    if any(c in adj[a] and c in adj[b]
           for a in range(len(adj)) for b in adj[a] for c in range(b + 1, len(adj))):
        rejected_triangle += 1
        continue
    if not connected(adj):
        rejected_disconnected += 1
        continue
    edge_count = sum(map(len, adj)) // 2
    records.append({"mask": mask, "vertices": [labels[i] for i in chosen],
                    "order": len(chosen), "size": edge_count,
                    "degrees": sorted(map(len, adj)),
                    "tree": edge_count == len(chosen) - 1,
                    "canonical": canonical_graph(adj),
                    "sets": [sorted(sets[i]) for i in chosen],
                    "edges": [[labels[chosen[i]], labels[chosen[j]]]
                              for i in range(len(chosen)) for j in adj[i] if i < j]})

groups = {}
for rec in records:
    groups.setdefault(rec["canonical"], []).append(rec)
maximal = [rec for rec in records
           if not any(rec["mask"] != other["mask"] and
                      rec["mask"] & other["mask"] == rec["mask"]
                      for other in records)]
max_groups = {}
for rec in maximal:
    max_groups.setdefault(rec["canonical"], []).append(rec)

output = {
    "template": {label: sorted(s) for label, s in zip(labels, sets)},
    "exact_masks_examined": 1 << 12,
    "rejected_distance": rejected_distance,
    "rejected_triangle": rejected_triangle,
    "rejected_disconnected": rejected_disconnected,
    "admitted_rooted_templates": len(records),
    "isomorphism_types": len(groups),
    "tree_isomorphism_types": sum(rs[0]["tree"] for rs in groups.values()),
    "max_order": max(rec["order"] for rec in records),
    "order_type_counts": {str(n): sum(rs[0]["order"] == n for rs in groups.values())
                          for n in sorted({r["order"] for r in records})},
    "maximal_template_count": len(maximal),
    "maximal_isomorphism_types": len(max_groups),
    "maximal_representatives": [rs[0] for rs in max_groups.values()],
    "all_representatives": [rs[0] for rs in groups.values()],
    "all_records": records,
}
outpath = BASE / "general_template_enum.json"
outpath.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
print(json.dumps({k: v for k, v in output.items()
                  if k not in ("all_records", "all_representatives", "template")}, indent=2))
