"""Exact finite normal-form enumeration for diameter-two Johnson trees.

Root has degree three. Symbols 0..2 and 5..7 are paired incident
swaps; 3,4 and 8,9 are the only potentially needed extra symbols.
"""
import itertools, json
from pathlib import Path

def canon(adj):
    n=len(adj)
    if n==1:return '()'
    alive=set(range(n)); deg=list(map(len,adj)); leaves=[v for v in alive if deg[v]<=1]
    while len(alive)>2:
        nl=[]
        for v in leaves:alive.remove(v)
        for v in leaves:
            for w in adj[v]:
                if w in alive:
                    deg[w]-=1
                    if deg[w]==1:nl.append(w)
        leaves=nl
    def enc(v,p):return '('+''.join(sorted(enc(w,v) for w in adj[v] if w!=p))+')'
    return min(enc(v,-1) for v in alive)

S=frozenset(range(5)); names=['o']; sets=[S]
for i in range(3):names.append('n'+str(i)); sets.append(S-{i}|{5+i})
for i in range(3):
    js=[j for j in range(3) if j!=i]
    for j in js:
        h=next(h for h in js if h!=j)
        names.append('d'+str(i)+str(j));sets.append(S-{i,j}|{5+i,5+h})
for i in range(3):
    js=set(range(3))-{i}
    for u in (3,4):names.append('P'+str(i)+str(u));sets.append(S-{i,u}|{5+j for j in js})
    for v in (8,9):names.append('Q'+str(i)+str(v));sets.append(S-js|{5+i,v})
n=len(sets); dist=[[len(x-y) for y in sets] for x in sets]
edges=[sum(1<<j for j in range(n) if dist[i][j]==1) for i in range(n)]
bad=[sum(1<<j for j in range(n) if dist[i][j]>2) for i in range(n)]
base=(1<<4)-1
seen={}; bysize={}; valid_count=0

def examine(mask,ecount):
    global valid_count
    size=mask.bit_count()
    if ecount!=size-1:return
    reach=base
    while True:
        new=reach
        for i in range(n):
            if reach>>i&1:new|=edges[i]&mask
        if new==reach:break
        reach=new
    if reach!=mask:return
    ids=[i for i in range(n) if mask>>i&1]
    mp={v:j for j,v in enumerate(ids)}
    adj=[[mp[j] for j in ids if dist[i][j]==1] for i in ids]
    c=canon(adj);valid_count+=1
    if c not in seen:
        seen[c]={'n':size,'names':[names[i] for i in ids],'sets':[sorted(sets[i]) for i in ids],'edges':[[mp[i],mp[j]] for i in ids for j in ids if i<j and dist[i][j]==1]}
        bysize[size]=bysize.get(size,0)+1

def rec(i,mask,ecount,degs):
    if i==n:
        examine(mask,ecount);return
    rec(i+1,mask,ecount,degs)
    if bad[i]&mask:return
    neigh=edges[i]&mask
    # Any nonstar admissible tree is subcubic.
    if neigh.bit_count()>3:return
    for j in range(i):
        if neigh>>j&1 and degs[j]>=3:return
    nd=degs.copy();nd[i]=neigh.bit_count()
    for j in range(i):
        if neigh>>j&1:nd[j]+=1
    # An existing cycle cannot be repaired by later insertions.
    reach=0
    for j in range(i):
        if not (neigh>>j&1):continue
        if reach>>j&1:return
        comp=1<<j
        while True:
            nxt=comp
            for h in range(i):
                if comp>>h&1:nxt|=edges[h]&mask
            if nxt==comp:break
            comp=nxt
        reach|=comp
    rec(i+1,mask|(1<<i),ecount+neigh.bit_count(),nd)

rec(4,base,3,[3,1,1,1]+[0]*(n-4))
items=sorted(seen.items(),key=lambda p:(p[1]['n'],p[0]))
print(json.dumps({'normal_form_vertices':n,'representations':valid_count,'distinct_trees':len(seen),'by_size':bysize},sort_keys=True))
for c,t in items:
    print(t['n'],c,t['names'],t['edges'])
Path(__file__).with_name('tree_template_results.json').write_text(json.dumps({'normal_form_vertices':n,'representations':valid_count,'distinct_trees':len(seen),'by_size':bysize,'trees':dict(items)},indent=2)+'\n')
