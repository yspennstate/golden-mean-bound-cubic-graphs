"""Numerical checks of the inequalities used in main.tex, on all small pieces.

    python check_steps.py N        all pieces with at most N vertices

A piece is a connected simple graph with all degrees at most 3 such that
3|W| - 2e(W) >= 3 for every nonempty vertex set W; a vertex of degree d
carries 3 - d stubs.  t = (sqrt 5 - 1)/2.  Needs networkx (isomorphism only).
The values f are computed in floating point, tolerance 1e-9.
"""
import sys
from itertools import combinations

import networkx as nx

T = (5 ** 0.5 - 1) / 2
PHI = 1 / T
EPS = 1e-9


def flow(adj, start, target=None, exits=None, banned=()):
    """Largest mass of a capped flow on simple paths from start (at most 1).

    Paths stop on arrival at target, or leave through an exit stub (one step).
    """
    used = set(banned)

    def f(v):
        if v == target:
            return 1.0
        used.add(v)
        total = T * exits.get(v, 0) if exits else 0.0
        for w in adj[v]:
            if total >= 1.0:
                break
            if w not in used:
                total += T * f(w)
        used.discard(v)
        return min(1.0, total)

    if start in used:
        return 0.0
    return f(start)


def boundary(adj, W):
    return sum(3 - sum(w in W for w in adj[v]) for v in W)


def subsets(vertices, lo=1):
    vs = list(vertices)
    for k in range(lo, len(vs) + 1):
        for c in combinations(vs, k):
            yield frozenset(c)


def connected(adj):
    seen, todo = set(), [next(iter(adj))]
    while todo:
        v = todo.pop()
        if v not in seen:
            seen.add(v)
            todo.extend(adj[v])
    return len(seen) == len(adj)


def is_piece(adj):
    return connected(adj) and all(boundary(adj, W) >= 3 for W in subsets(adj))


def all_pieces(N):
    level = [{0: []}]
    for n in range(1, N + 1):
        if n > 1:
            buckets, new = {}, []
            for g in level:
                free = [v for v in g if len(g[v]) < 3]
                for d in (1, 2, 3):
                    for nb in combinations(free, d):
                        h = {v: list(a) for v, a in g.items()}
                        h[n - 1] = list(nb)
                        for v in nb:
                            h[v].append(n - 1)
                        if not is_piece(h):
                            continue
                        G = nx.Graph([(u, w) for u in h for w in h[u]])
                        key = nx.weisfeiler_lehman_graph_hash(G, iterations=4)
                        if any(nx.is_isomorphic(G, K) for K in buckets.get(key, [])):
                            continue
                        buckets.setdefault(key, []).append(G)
                        new.append(h)
            level = new
        yield n, level


def delete(adj, gone):
    return {v: [w for w in a if w not in gone] for v, a in adj.items() if v not in gone}


def stub_list(adj):
    return [v for v in adj for _ in range(3 - len(adj[v]))]


def check(adj, count, low):
    n = len(adj)
    st = stub_list(adj)
    s = len(st)
    memo = {}

    def f(i, y):
        key = (st[i], st[y])
        if key not in memo:
            memo[key] = flow(adj, st[i], target=st[y])
        return memo[key]

    def note(name, surplus):
        count[name] = count.get(name, 0) + 1
        low[name] = min(low.get(name, 9.0), surplus)

    tight = [W for W in subsets(adj, 2) if boundary(adj, W) == 3]

    # Lemmas U and A
    if s == 3:
        for i in range(3):
            for y in range(3):
                if i != y:
                    note("U", f(i, y) - 1)
    for y in range(s):
        for z in [None] + [z for z in range(s) if z != y]:
            total = sum(f(i, y) for i in range(s) if i not in (y, z))
            if z is None:
                note("A0", total - 2)
            else:
                sep = st[y] != st[z] and not any(st[y] in W and st[z] in W for W in tight)
                note("A2" if sep else "A1", total - (PHI if sep else 1))

    # contraction of a set with three leaving edges
    for X in tight:
        if len(X) == n:
            continue
        x = max(adj) + 1
        con = {v: [x if w in X else w for w in a] for v, a in adj.items() if v not in X}
        con[x] = [w for v in X for w in adj[v] if w not in X]
        assert is_piece(con)
        for i in range(s):
            for y in range(s):
                if i != y:
                    a = x if st[i] in X else st[i]
                    b = x if st[y] in X else st[y]
                    note("contraction", f(i, y) - flow(con, a, target=b))

    # cycle construction for the exit lemma
    for x in range(s):
        for z in [None] + [z for z in range(s) if z != x]:
            if z is not None and any(st[x] in W and st[z] in W for W in subsets(adj) if boundary(adj, W) == 3):
                continue
            out = [k for k in range(s) if k not in (x, z)]
            if len(out) < 2 or n > 7:
                continue
            h = 1 if z is None else 2
            L = len(out) + 3 - h
            base = max(adj) + 1
            big = {v: list(a) for v, a in adj.items()}
            for c in range(L):
                big[base + c] = [base + (c - 1) % L, base + (c + 1) % L]
            for c, o in enumerate(out):
                big[st[o]].append(base + c)
                big[base + c].append(st[o])
            if len(big) <= 14:
                note("cycle_is_piece", 0.0 if is_piece(big) else -1.0)

    # two excluded stubs (the question about G minus a vertex)
    for trio in combinations(range(s), 3):
        ends = {st[k] for k in trio}
        if len(ends) < 3 or s - 3 < 1:
            continue
        if any(boundary(adj, W) < 2 * len(W & ends) for W in subsets(adj)):
            continue
        exits = {}
        for k in range(s):
            if k not in trio:
                exits[st[k]] = exits.get(st[k], 0) + 1
        for x in trio:
            others = ends - {st[x]}
            # the other two stubs are dead ends
            note("two_excluded", flow(adj, st[x], exits=exits) - 1)

    # suppression and the two-input case
    if n >= 2 and s >= 4 and not [W for W in tight if len(W) < n] and len(set(st)) == s:
        for i in range(s):
            a = st[i]
            p, q = adj[a]
            assert q not in adj[p]
            sup = delete(adj, {a})
            sup[p].append(q)
            sup[q].append(p)
            assert is_piece(sup)
            rem = delete(adj, {a})
            for y in range(s):
                if y == i:
                    continue
                v = st[y]
                D = flow(rem, p, target=v) + flow(rem, q, target=v)
                note("first_step", f(i, y) - min(1.0, T * D))
                for j in range(s):
                    if j not in (i, y):
                        rhs = T * flow(sup, st[j], target=v) + (1 - T) * flow(rem, st[j], target=v)
                        note("suppression", f(j, y) - rhs)
        if s == 4:
            for i, j in combinations(range(s), 2):
                y, z = [k for k in range(s) if k not in (i, j)]
                for y, z in ((y, z), (z, y)):
                    v = st[y]
                    d1 = flow(adj, st[j], target=v, banned={st[i]})
                    d2 = flow(adj, st[i], target=v, banned={st[j]})
                    note("two_inputs", d1 + d2 - 1)


def main(N):
    for n, level in all_pieces(N):
        count, low = {}, {}
        for adj in level:
            check(adj, count, low)
        print(n, len(level), {k: (count[k], round(low[k], 9)) for k in sorted(count)}, flush=True)
        assert all(v > -EPS for k, v in low.items() if k != "two_excluded")


if __name__ == "__main__":
    main(int(sys.argv[1]))
