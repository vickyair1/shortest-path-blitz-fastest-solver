import os
from heapq import heappush, heappop

INF = 1 << 62
SHIFT = 15
MASK = (1 << SHIFT) - 1
DIAL_MAX_W = 256


def solve() -> None:
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    answers = ["-1"] * q

    if m == 0:
        base = 3
        for i in range(q):
            s = nums[base + 2 * i]
            t = nums[base + 2 * i + 1]
            if s == t:
                answers[i] = "0"
        write_out(name, answers)
        return

    adj = [[] for _ in range(n)]
    max_w = 0
    pos = 3
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((w << SHIFT) | v)
        if w > max_w:
            max_w = w

    by_source = {}
    for i in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        bucket = by_source.get(s)
        if bucket is None:
            by_source[s] = [(t, i)]
        else:
            bucket.append((t, i))

    dist = [INF] * n
    want = bytearray(n)
    if max_w <= DIAL_MAX_W:
        run = dial_search
    else:
        run = heap_search

    for s, items in by_source.items():
        targets = set()
        for t, _i in items:
            targets.add(t)
        if len(targets) == 1 and s in targets:
            for _t, i in items:
                answers[i] = "0"
            continue
        for t in targets:
            want[t] = 1
        touched = run(adj, dist, s, want, len(targets), max_w)
        for t in targets:
            want[t] = 0
        cache = {}
        for t, i in items:
            a = cache.get(t)
            if a is None:
                d = dist[t]
                a = "-1" if d == INF else str(d)
                cache[t] = a
            answers[i] = a
        for v in touched:
            dist[v] = INF

    write_out(name, answers)


def heap_search(adj, dist, s, want, remaining, _max_w):
    touched = [s]
    dist[s] = 0
    heap = [s]
    push = heappush
    pop = heappop
    mask = MASK
    shift = SHIFT
    inf = INF
    while heap:
        key = pop(heap)
        v = key & mask
        d = key >> shift
        if d != dist[v]:
            continue
        if want[v]:
            remaining -= 1
            if remaining == 0:
                break
        for e in adj[v]:
            nv = e & mask
            nd = d + (e >> shift)
            cur_d = dist[nv]
            if nd < cur_d:
                if cur_d == inf:
                    touched.append(nv)
                dist[nv] = nd
                push(heap, (nd << shift) | nv)
    return touched


def dial_search(adj, dist, s, want, remaining, max_w):
    size = max_w + 1
    buckets = [[] for _ in range(size)]
    touched = [s]
    dist[s] = 0
    buckets[0].append(s)
    in_system = 1
    cur = 0
    idx = 0
    mask = MASK
    shift = SHIFT
    inf = INF
    while in_system:
        bucket = buckets[idx]
        if not bucket:
            cur += 1
            idx += 1
            if idx == size:
                idx = 0
            continue
        v = bucket.pop()
        in_system -= 1
        if dist[v] != cur:
            continue
        if want[v]:
            remaining -= 1
            if remaining == 0:
                break
        for e in adj[v]:
            nv = e & mask
            nd = cur + (e >> shift)
            cur_d = dist[nv]
            if nd < cur_d:
                if cur_d == inf:
                    touched.append(nv)
                dist[nv] = nd
                b = idx + (e >> shift)
                if b >= size:
                    b -= size
                buckets[b].append(nv)
                in_system += 1
    return touched


def write_out(name, answers):
    stem = name[:-3] if name.endswith(".in") else name
    out = "\n".join(answers)
    if answers:
        out += "\n"
    with open("/output/" + stem + ".out", "w") as fh:
        fh.write(out)


if __name__ == "__main__":
    solve()
