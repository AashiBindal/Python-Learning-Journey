import sys


def main():
    tok = sys.stdin.read().split()
    p = 0
    N = int(tok[p]); M = int(tok[p + 1]); p += 2
    grid = tok[p:p + N * M]; p += N * M
    T = int(tok[p]); p += 1
    K = int(tok[p]) if p < len(tok) else 0; p += 1

    # cnt[t][cell] = number of active cooling zones over cell at time t
    cnt = [[0] * (N * M) for _ in range(T + 2)]
    for _ in range(K):
        t = int(tok[p]); r1 = int(tok[p + 1]); c1 = int(tok[p + 2])
        r2 = int(tok[p + 3]); c2 = int(tok[p + 4]); p += 5
        size = (r2 - r1 + 1) * (c2 - c1 + 1)
        times = [t] if size <= 4 else [t, t + 1]
        for tt in times:
            if 1 <= tt <= T:
                row = cnt[tt]
                for r in range(r1 - 1, r2):
                    for c in range(c1 - 1, c2):
                        row[r * M + c] += 1

    if T > N * M:
        sys.stdout.write("Impossible")
        return

    safe = [[cnt[t][i] <= 1 for i in range(N * M)] for t in range(T + 1)]
    nbr = []
    for r in range(N):
        for c in range(M):
            lst = []
            if r > 0: lst.append((r - 1) * M + c)
            if r < N - 1: lst.append((r + 1) * M + c)
            if c > 0: lst.append(r * M + c - 1)
            if c < M - 1: lst.append(r * M + c + 1)
            nbr.append(lst)

    # can[t][i]: from cell i at time t, time T can be reached (ignoring revisits)
    can = [[False] * (N * M) for _ in range(T + 1)]
    can[T] = safe[T][:]
    for t in range(T - 1, 0, -1):
        nxt = can[t + 1]
        cur = can[t]
        st = safe[t]
        for i in range(N * M):
            if st[i]:
                for j in nbr[i]:
                    if nxt[j]:
                        cur[i] = True
                        break

    found = []          # complete paths found (stop after 2)
    visited = [False] * (N * M)
    path = []

    sys.setrecursionlimit(10000)

    def dfs(i, t):
        if len(found) >= 2:
            return
        if t == T:
            found.append(path[:])
            return
        for j in nbr[i]:
            if not visited[j] and can[t + 1][j]:
                visited[j] = True; path.append(j)
                dfs(j, t + 1)
                visited[j] = False; path.pop()
                if len(found) >= 2:
                    return

    for s in range(N * M):
        if can[1][s]:
            visited[s] = True; path.append(s)
            dfs(s, 1)
            visited[s] = False; path.pop()
            if len(found) >= 2:
                break

    if len(found) == 1:
        sys.stdout.write(''.join(grid[i] for i in found[0]))
    else:
        sys.stdout.write("Impossible")


main()