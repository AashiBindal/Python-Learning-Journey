import sys


def main():
    lines = [l.split() for l in sys.stdin.read().strip().split('\n') if l.strip()]
    n = int(lines[0][0])
    cmds = lines[1:n + 1]

    PRIO = {'EMERGENCY': 0, 'INSPECTION': 1, 'LAND': 2, 'TAKEOFF': 3, 'RESERVE': 4}
    CMD_RANK = {'CANCEL': 0, 'BLOCK': 1, 'EMERGENCY': 2, 'LAND': 3,
                'TAKEOFF': 4, 'RESERVE': 5, 'T': 6}

    events = {}          # time -> list of (rank, input index, command)
    queries = []
    for idx, c in enumerate(cmds):
        t = int(c[1])
        events.setdefault(t, []).append((CMD_RANK[c[0]], idx, c))
        if c[0] == 'T':
            queries.append(t)
    if not queries:
        return
    last = max(queries)

    # an operation: [type, remaining, key(prio, entry time, order), id]
    waiting = []         # list of ops
    running = None
    blocked = False
    block_end = -1
    insp_counter = 0
    answers = {}

    def pick():
        nonlocal running
        if running is None and not blocked and waiting:
            best = min(waiting, key=lambda o: o[2])
            waiting.remove(best)
            running = best

    for t in range(0, last + 1):
        # 1. completions / block end
        if running is not None and running[1] == 0:
            if running[0] in ('LAND', 'EMERGENCY'):
                insp_counter += 1
                waiting.append(['INSPECTION', 2, (1, t, 10 ** 6 + insp_counter), None])
            running = None
        if blocked and t >= block_end:
            blocked = False
        pick()

        # 2. commands at this time
        for rank, idx, c in sorted(events.get(t, [])):
            typ = c[0]
            if typ == 'CANCEL':
                oid = c[2]
                if running is not None and running[3] == oid:
                    running = None
                else:
                    for o in waiting:
                        if o[3] == oid:
                            waiting.remove(o)
                            break
            elif typ == 'BLOCK':
                end = t + int(c[2])
                if blocked:
                    block_end = max(block_end, end)
                else:
                    blocked = True
                    block_end = end
                    if running is not None:
                        waiting.append(running)
                        running = None
            elif typ in PRIO:
                op = [typ, int(c[3]), (PRIO[typ], t, idx), c[2]]
                if typ == 'EMERGENCY' and not blocked and running is not None \
                        and running[0] != 'EMERGENCY':
                    waiting.append(running)      # pause current operation
                    running = None
                waiting.append(op)
        pick()

        # 3. queries
        if blocked or (running is not None and running[0] in ('INSPECTION', 'EMERGENCY')):
            answers[t] = 3
        else:
            answers[t] = 2

        # advance one time unit
        if running is not None:
            running[1] -= 1

    out = [str(answers[q]) for q in sorted(queries)]
    sys.stdout.write('\n'.join(out))


main()