import sys
import heapq


def main():
    tok = sys.stdin.read().split()
    p = 0

    def nxt():
        nonlocal p
        p += 1
        return int(tok[p - 1])

    N = nxt(); M = nxt(); B = nxt(); K = nxt()
    edges = []
    for _ in range(M):
        u = nxt(); v = nxt(); t = nxt(); o = nxt()
        edges.append((u, v, t, o))
    workers = [nxt() for _ in range(K)]
    R = nxt()
    refill = [False] * (N + 1)
    for _ in range(R):
        refill[nxt()] = True
    C = nxt()
    collapse_id = {}
    for i in range(C):
        u = nxt(); v = nxt()
        collapse_id[(min(u, v), max(u, v))] = i
    S = nxt(); D = nxt()

    wbit = [0] * (N + 1)
    for i, w in enumerate(workers):
        wbit[w] |= 1 << i
    FULL = (1 << K) - 1

    # adjacency: (neighbour, time, oxygen, collapse bit or 0)
    adj = [[] for _ in range(N + 1)]
    for u, v, t, o in edges:
        key = (min(u, v), max(u, v))
        cb = (1 << collapse_id[key]) if key in collapse_id else 0
        adj[u].append((v, t, o, cb))
        adj[v].append((u, t, o, cb))

    # state = (node, oxygen, rescued mask, collapsed mask)
    start = (S, B, wbit[S], 0)
    dist = {start: 0}
    pq = [(0, S, B, wbit[S], 0)]
    best = {}
    while pq:
        d, u, ox, wm, cm = heapq.heappop(pq)
        if dist.get((u, ox, wm, cm), 1 << 60) < d:
            continue
        key = (u, wm, cm)
        if best.get(key, -1) >= ox:      # dominated: earlier and more oxygen
            continue
        best[key] = ox
        if u == D and wm == FULL:
            sys.stdout.write(str(d))
            return
        for v, t, o, cb in adj[u]:
            if o > ox or (cb and cm & cb):
                continue
            nox = B if refill[v] else ox - o
            nwm = wm | wbit[v]
            ncm = cm | cb
            nd = d + t
            if best.get((v, nwm, ncm), -1) >= nox:
                continue
            st = (v, nox, nwm, ncm)
            if nd < dist.get(st, 1 << 60):
                dist[st] = nd
                heapq.heappush(pq, (nd, v, nox, nwm, ncm))
    sys.stdout.write('-1')


main()