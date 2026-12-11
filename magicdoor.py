import sys
import heapq


def main():
    tok = sys.stdin.read().split()
    p = 0

    def nxt():
        nonlocal p
        p += 1
        return int(tok[p - 1])

    N = nxt(); M = nxt(); S = nxt(); D = nxt(); E = nxt(); K = nxt(); P = nxt()
    doors = []
    adj = [[] for _ in range(N + 1)]
    for j in range(M):
        u = nxt(); v = nxt(); c = nxt(); r = nxt()
        doors.append((u, v, c, r))
        adj[u].append((v, j))
        adj[v].append((u, j))
    key_room = [0] * (K + 1)
    for k in range(1, K + 1):
        key_room[k] = nxt()
    switches = []
    for _ in range(P):
        room = nxt()
        L = nxt(); unl = [nxt() - 1 for _ in range(L)]
        B = nxt(); dis = [nxt() - 1 for _ in range(B)]
        switches.append((room, unl, dis))

    if S == D:
        sys.stdout.write('0')
        return

    # rooms that matter when first entered (hold keys or switches)
    important = sorted(set(key_room[1:]) | set(s[0] for s in switches))
    rid = {r: i for i, r in enumerate(important)}

    cache = {}

    def info(vmask):
        """keys collected, doors unlocked by switches, doors disabled."""
        res = cache.get(vmask)
        if res is None:
            keys = 0
            unl = 0
            dis = 0
            for k in range(1, K + 1):
                if vmask >> rid[key_room[k]] & 1:
                    keys |= 1 << k
            for room, ul, dl in switches:
                if vmask >> rid[room] & 1:
                    for d in ul:
                        unl |= 1 << d
                    for d in dl:
                        dis |= 1 << d
            res = (keys, unl, dis)
            cache[vmask] = res
        return res

    def enter(vmask, room):
        if room in rid:
            vmask |= 1 << rid[room]
        return vmask

    # state: (room, visited important rooms, doors unlocked by spending a key)
    v0 = enter(0, S)
    start = (S, v0, 0)
    dist = {start: 0}
    pq = [(0, S, v0, 0)]
    while pq:
        d, u, vm, ku = heapq.heappop(pq)
        if dist.get((u, vm, ku), 1 << 60) < d:
            continue
        if u == D:
            sys.stdout.write(str(d))
            return
        keys, sunl, dis = info(vm)
        # keys already consumed: those whose door is in ku
        used = 0
        x = ku
        while x:
            low = x & -x
            j = low.bit_length() - 1
            used |= 1 << doors[j][3]
            x ^= low
        for v, j in adj[u]:
            if dis >> j & 1:
                continue
            c = doors[j][2]
            nd = d + c
            if nd > E:
                continue
            r = doors[j][3]
            nku = ku
            if r != 0 and not (sunl >> j & 1) and not (ku >> j & 1):
                if (keys >> r & 1) and not (used >> r & 1):
                    nku = ku | (1 << j)          # spend key r on this door
                else:
                    continue
            nvm = vm if v == D else enter(vm, v)
            st = (v, nvm, nku)
            if nd < dist.get(st, 1 << 60):
                dist[st] = nd
                heapq.heappush(pq, (nd, v, nvm, nku))
    sys.stdout.write('-1')


main()