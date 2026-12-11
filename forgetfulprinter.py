import sys
from array import array


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        sys.stdout.write('')
        return
    n = int(data[0])
    if n == 0:
        sys.stdout.write('')
        return

    S = 1
    while S < n + 1:
        S <<= 1
    # Segment tree over tape slots (leaf = S + slot).
    # U = visible unprotected letters, P = visible protected letters,
    # K = lazy "all unprotected letters below are deleted".
    U = [0] * (2 * S)
    P = [0] * (2 * S)
    K = [0] * (2 * S)
    letter = [''] * S
    log = array('q')              # change log: node | U<<17 | P<<33 | K<<49
    M17 = (1 << 17) - 1
    M16 = (1 << 16) - 1

    def write(i, u, p, k):
        if U[i] != u or P[i] != p or K[i] != k:
            log.append(i | (U[i] << 17) | (P[i] << 33) | (K[i] << 49))
            U[i] = u; P[i] = p; K[i] = k

    def kill(c):
        if U[c]:
            write(c, 0, P[c], 1 if c < S else 0)

    def push(i):
        if K[i]:
            kill(2 * i); kill(2 * i + 1)
            write(i, U[i], P[i], 0)

    def leaf_update(pos, mode):     # 0 new letter, 1 toggle lock, 2 delete
        i = 1
        path = []
        lo = 0; hi = S - 1
        while i < S:
            push(i)
            path.append(i)
            mid = (lo + hi) >> 1
            if pos <= mid:
                i = 2 * i; hi = mid
            else:
                i = 2 * i + 1; lo = mid + 1
        if mode == 0:
            write(i, 1, 0, 0)
        elif mode == 1:
            if U[i]:
                write(i, 0, 1, 0)
            else:
                write(i, 1, 0, 0)
        else:
            write(i, 0, P[i], 0)
        for j in reversed(path):
            a = 2 * j; b = a + 1
            write(j, U[a] + U[b], P[a] + P[b], 0)

    def kill_suffix(a):             # delete unprotected letters in [a, end]
        i = 1
        path = []
        lo = 0; hi = S - 1
        while i < S:
            push(i)
            path.append(i)
            mid = (lo + hi) >> 1
            if a <= mid:
                kill(2 * i + 1)
                i = 2 * i; hi = mid
            else:
                i = 2 * i + 1; lo = mid + 1
        kill(i)
        for j in reversed(path):
            x = 2 * j; y = x + 1
            write(j, U[x] + U[y], P[x] + P[y], 0)

    def kth_from_right(k):          # k-th unprotected letter from the right
        if U[1] < k:
            return -1
        i = 1; kl = 0
        while i < S:
            kl = kl or K[i]
            r = 2 * i + 1
            ur = 0 if kl else U[r]
            if k <= ur:
                i = r
            else:
                k -= ur; i = r - 1
        return i - S

    def rightmost_visible():
        if U[1] + P[1] == 0:
            return -1
        i = 1; kl = 0
        while i < S:
            kl = kl or K[i]
            r = 2 * i + 1
            if (0 if kl else U[r]) + P[r] > 0:
                i = r
            else:
                i = r - 1
        return i - S

    ln = 0       # tape length (slots used, markers included)
    lm = -1      # position of last invisible marker
    hL = array('q'); hN = array('i'); hM = array('i')   # undo history
    idx = 1
    for _ in range(n):
        cmd = data[idx]; idx += 1
        s = lm + 1
        if cmd == b'UNDO':
            if hN:
                L = hL.pop(); ln = hN.pop(); lm = hM.pop()
                while len(log) > L:
                    v = log.pop()
                    i = v & M17
                    U[i] = (v >> 17) & M16
                    P[i] = (v >> 33) & M16
                    K[i] = (v >> 49) & 1
            continue
        if cmd == b'PRINT':
            ch = data[idx].decode(); idx += 1
            if 'a' <= ch <= 'z':
                hL.append(len(log)); hN.append(ln); hM.append(lm)
                letter[ln] = ch
                leaf_update(ln, 0)
                ln += 1
            elif 'A' <= ch <= 'Z':
                hL.append(len(log)); hN.append(ln); hM.append(lm)
                pos = kth_from_right(1)
                if pos >= s:
                    leaf_update(pos, 2)
                letter[ln] = ch
                leaf_update(ln, 0)
                ln += 1
            elif ch == '#':
                hL.append(len(log)); hN.append(ln); hM.append(lm)
                lm = ln
                ln += 1
            else:  # '~'
                pos = kth_from_right(1)
                if pos >= s:
                    hL.append(len(log)); hN.append(ln); hM.append(lm)
                    leaf_update(pos, 2)
        elif cmd == b'BACKSPACE':
            pos = kth_from_right(1)
            if pos >= s:
                hL.append(len(log)); hN.append(ln); hM.append(lm)
                leaf_update(pos, 2)
        elif cmd == b'LOCK':
            pos = rightmost_visible()
            if pos >= s:
                hL.append(len(log)); hN.append(ln); hM.append(lm)
                leaf_update(pos, 1)
        elif cmd == b'ERASE':
            k = int(data[idx]); idx += 1
            if kth_from_right(1) >= s:
                pos = kth_from_right(k)
                frm = pos if pos > s else s
                hL.append(len(log)); hN.append(ln); hM.append(lm)
                kill_suffix(frm)

    # push all lazy flags down, then read the leaves
    for i in range(1, S):
        if K[i]:
            a = 2 * i
            U[a] = 0; U[a + 1] = 0
            if a < S:
                K[a] = 1; K[a + 1] = 1
    out = [letter[p] for p in range(ln) if U[S + p] or P[S + p]]
    sys.stdout.write(''.join(out))


main()