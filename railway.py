import sys
import re
import math
from collections import deque


def bearing(a, b):
    """Clockwise angle from North of the direction a -> b, in [0, 360)."""
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    ang = math.degrees(math.atan2(dx, dy))
    if ang < 0:
        ang += 360.0
    if ang >= 360.0:
        ang -= 360.0
    return ang


def main():
    lines = [l.strip() for l in sys.stdin.read().split('\n')]
    lines = [l for l in lines if l != '']
    n = int(lines[0])
    tracks = {}
    for i in range(1, n + 1):
        x1, y1, x2, y2 = map(int, lines[i].split())
        tracks[i] = ((x1, y1), (x2, y2))
    cat_lines = lines[n + 1:n + 4]
    query = lines[n + 4].strip() if len(lines) > n + 4 else ''

    # ---------- find Terminus (3-loop) and Junctions (4-loops) ----------
    pt_edges = {}                       # point -> list of (other point, track)
    for t, (a, b) in tracks.items():
        if a == b:
            continue
        pt_edges.setdefault(a, []).append((b, t))
        pt_edges.setdefault(b, []).append((a, t))

    tri = None
    for t1, (p, q) in tracks.items():
        if tri or p == q:
            continue
        for r, t2 in pt_edges.get(q, []):
            if t2 == t1 or r == p or r == q:
                continue
            for s, t3 in pt_edges.get(r, []):
                if s == p and t3 not in (t1, t2):
                    tri = frozenset((t1, t2, t3))
                    break
            if tri:
                break
    if tri is None:
        tri = frozenset()

    quads = set()
    for t1, (p, q) in tracks.items():
        if p == q:
            continue
        for r, t2 in pt_edges.get(q, []):
            if t2 == t1 or r in (p, q):
                continue
            for s, t3 in pt_edges.get(r, []):
                if t3 in (t1, t2) or s in (p, q, r):
                    continue
                for u, t4 in pt_edges.get(s, []):
                    if u == p and t4 not in (t1, t2, t3):
                        quads.add(frozenset((t1, t2, t3, t4)))
    junctions = [qd for qd in quads if not (qd & tri)]
    used = set()
    jlist = []
    for qd in sorted(junctions, key=lambda s: sorted(s)):
        if qd & used:
            continue
        used |= qd
        jlist.append(qd)

    # ---------- positions ----------
    # pid: ordinary track -> its number; junction -> 1000 + k; terminus -> 0
    pos_points = {}
    pos_kind = {}
    pos_num = {}                        # internal number for tie-breaks
    track_pos = {}
    TERM = 0
    if tri:
        pts = set()
        for t in tri:
            pts.update(tracks[t])
            track_pos[t] = TERM
        pos_points[TERM] = pts
        pos_kind[TERM] = 'T'
        pos_num[TERM] = min(tri)
    for k, qd in enumerate(jlist):
        pid = 1000 + k
        pts = set()
        for t in qd:
            pts.update(tracks[t])
            track_pos[t] = pid
        pos_points[pid] = pts
        pos_kind[pid] = 'J'
        pos_num[pid] = min(qd)
    for t in tracks:
        if t not in track_pos:
            track_pos[t] = t
            pos_points[t] = set(tracks[t])
            pos_kind[t] = 'R'
            pos_num[t] = t

    pids = list(pos_points)
    adj = {p: [] for p in pids}
    for i in range(len(pids)):
        for j in range(i + 1, len(pids)):
            a, b = pids[i], pids[j]
            if pos_points[a] & pos_points[b]:
                adj[a].append(b)
                adj[b].append(a)

    INF = float('inf')
    dist = {p: INF for p in pids}
    if tri:
        dist[TERM] = 0
        dq = deque([TERM])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if dist[v] == INF:
                    dist[v] = dist[u] + 1
                    dq.append(v)

    def centroid(pid):
        pts = pos_points[pid]
        return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))

    def shared_point(a, b):
        return min(pos_points[a] & pos_points[b])

    # ---------- trains ----------
    trains = []
    order = 0
    for cat, line in enumerate(cat_lines):
        if line.upper() == 'NULL':
            continue
        for name, num in re.findall(r'([A-Z]+)(\d+)', line):
            t = int(num)
            trains.append({'name': name, 'cat': cat, 'start_track': t,
                           'pos': track_pos.get(t, t), 'entry_time': 0,
                           'entry_track': t, 'order': order,
                           'arrived': None, 'platform': None})
            order += 1

    qt = None
    for tr in trains:
        if tr['name'] == query:
            qt = tr
    if qt is None or dist[qt['pos']] == INF:
        sys.stdout.write('-1')
        return

    occ = {p: 0 for p in pids}
    platform = 0
    for tr in trains:
        if tr['pos'] == TERM:          # starts on a Terminus side: already arrived
            platform += 1
            tr['platform'] = platform
            tr['arrived'] = 0
        else:
            occ[tr['pos']] += 1
        tr['min'] = dist[tr['pos']]

    def track_angle_from(track, point):
        a, b = tracks[track]
        other = b if a == point else a
        if other == point:
            return 0.0
        return bearing(point, other)

    second = 0
    while qt['arrived'] is None:
        second += 1
        moved = set()
        released = set()
        term_entered = False
        any_move = False

        while True:
            best = None
            for idx, tr in enumerate(trains):
                if tr['arrived'] is not None or idx in moved:
                    continue
                p = tr['pos']
                if p in released or dist[p] == INF or dist[p] == 0:
                    continue
                cands = []
                for q in adj[p]:
                    if dist[q] != dist[p] - 1:
                        continue
                    if pos_kind[q] == 'T':
                        full = term_entered
                    elif pos_kind[q] == 'J':
                        full = occ[q] >= 2
                    else:
                        full = occ[q] >= 1
                    sp = shared_point(p, q)
                    if pos_kind[q] == 'R':
                        ang = track_angle_from(q, sp)
                    else:
                        c = centroid(q)
                        ang = bearing(sp, c) if c != sp else 0.0
                    cands.append((full, ang, pos_num[q], q))
                if not cands:
                    continue
                cands.sort()
                full, _, _, nxt = cands[0]
                if full:
                    continue
                # priority key
                if pos_kind[p] == 'J':
                    et = tr['entry_track']
                    jp = pos_points[p] & set(tracks[et])
                    if tr['entry_time'] == 0 and track_pos.get(et) == p:
                        # started inside: use its starting track
                        sp2 = pos_points[p] & pos_points[nxt]
                        a, b = tracks[et]
                        meet = a if a in sp2 else (b if b in sp2 else a)
                        other = b if meet == a else a
                        ang = bearing(meet, other)
                    else:
                        meet = min(jp) if jp else tracks[et][0]
                        ang = track_angle_from(et, meet)
                    key = (tr['cat'], tr['entry_time'], ang, et, tr['order'])
                else:
                    meet_pts = pos_points[p] & pos_points[nxt]
                    meet = min(meet_pts)
                    ang = track_angle_from(p, meet)
                    key = (tr['cat'], 0, ang, p, tr['order'])
                if best is None or key < best[0]:
                    best = (key, idx, nxt)
            if best is None:
                break
            _, idx, nxt = best
            tr = trains[idx]
            p = tr['pos']
            occ[p] -= 1
            released.add(p)
            moved.add(idx)
            any_move = True
            if pos_kind[nxt] == 'T':
                term_entered = True
                platform += 1
                tr['platform'] = platform
                tr['arrived'] = second
                tr['pos'] = nxt
            else:
                occ[nxt] += 1
                if pos_kind[nxt] == 'J':
                    tr['entry_time'] = second
                    tr['entry_track'] = p if pos_kind[p] == 'R' else tr['entry_track']
                tr['pos'] = nxt

        if not any_move:                # nothing can ever move again
            break

    if qt['arrived'] is None:
        sys.stdout.write('-1')
    else:
        sys.stdout.write('%dP-%dsec' % (qt['platform'], qt['arrived'] - qt['min']))


main()