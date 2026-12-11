import os
from heapq import heapify, heappop


def solve(data):
    it = map(int, data.split())
    n = next(it)
    m = next(it)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    need = n - 1
    # Short lines imply small weights: bucket by weight instead of sorting.
    if len(data) < 16 * m + 64:
        nums = list(it)
        us, vs, ws = nums[0::3], nums[1::3], nums[2::3]
        wmax = max(ws) if ws else 0
        if wmax < 4096:
            buckets = [[] for _ in range(wmax + 1)]
            for u, v, w in zip(us, vs, ws):
                if u != v:
                    buckets[w].append((u << 16) | v)
            for w, bucket in enumerate(buckets):
                for e in bucket:
                    a = e >> 16
                    b = e & 65535
                    while parent[a] != a:
                        parent[a] = parent[parent[a]]
                        a = parent[a]
                    while parent[b] != b:
                        parent[b] = parent[parent[b]]
                        b = parent[b]
                    if a != b:
                        if rank[a] < rank[b]:
                            a, b = b, a
                        parent[b] = a
                        if rank[a] == rank[b]:
                            rank[a] += 1
                        total += w
                        taken += 1
                        if taken == need:
                            return total
            return -1
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(us, vs, ws) if u != v]
        edges.sort()
    else:
        # Packed edges: one int per edge, weight in the high bits, so a
        # plain int sort orders by weight. Loops are dropped while packing.
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it) if u != v]
        if m > 8 * n:
            # Dense graph: only n-1 edges are needed, so heapify and pop
            # smallest-first instead of sorting every edge.
            heapify(edges)
            pop = heappop
            while edges:
                e = pop(edges)
                a = (e >> 16) & 65535
                b = e & 65535
                while parent[a] != a:
                    parent[a] = parent[parent[a]]
                    a = parent[a]
                while parent[b] != b:
                    parent[b] = parent[parent[b]]
                    b = parent[b]
                if a != b:
                    if rank[a] < rank[b]:
                        a, b = b, a
                    parent[b] = a
                    if rank[a] == rank[b]:
                        rank[a] += 1
                    total += e >> 32
                    taken += 1
                    if taken == need:
                        return total
            return -1
        edges.sort()
    for e in edges:
        a = (e >> 16) & 65535
        b = e & 65535
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        while parent[b] != b:
            parent[b] = parent[parent[b]]
            b = parent[b]
        if a != b:
            if rank[a] < rank[b]:
                a, b = b, a
            parent[b] = a
            if rank[a] == rank[b]:
                rank[a] += 1
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
