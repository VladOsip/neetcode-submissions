from math import inf


class SegmentTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [inf] * (4 * n)
        self.lazy = [inf] * (4 * n)

    def _push(self, i: int, lo: int, hi: int, val: float = inf) -> None:
        lazy = self.lazy
        if val < lazy[i]:
            lazy[i] = val
        if lazy[i] == inf:
            return
        cur = lazy[i]
        tree = self.tree
        if cur < tree[i]:
            tree[i] = cur
        if lo < hi:
            lazy[2 * i + 1] = min(lazy[2 * i + 1], cur)
            lazy[2 * i + 2] = min(lazy[2 * i + 2], cur)
        lazy[i] = inf

    def update(self, left: int, right: int, val: int, i: int = 0, lo: int = 0, hi: int | None = None) -> None:
        if hi is None:
            hi = self.n - 1
        self._push(i, lo, hi)
        if lo > right or hi < left:
            return
        if left <= lo and hi <= right:
            self._push(i, lo, hi, val)
            return
        mid = (lo + hi) // 2
        self.update(left, right, val, 2 * i + 1, lo, mid)
        self.update(left, right, val, 2 * i + 2, mid + 1, hi)
        self.tree[i] = min(self.tree[2 * i + 1], self.tree[2 * i + 2])

    def query(self, idx: int, i: int = 0, lo: int = 0, hi: int | None = None) -> float:
        if hi is None:
            hi = self.n - 1
        self._push(i, lo, hi)
        if lo == hi:
            return self.tree[i]
        mid = (lo + hi) // 2
        if idx <= mid:
            return self.query(idx, 2 * i + 1, lo, mid)
        return self.query(idx, 2 * i + 2, mid + 1, hi)


class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        coords = {p for start, end in intervals for p in (start, end)} | set(queries)
        compress = {p: i for i, p in enumerate(sorted(coords))}

        seg = SegmentTree(len(compress))
        for start, end in intervals:
            seg.update(compress[start], compress[end], end - start + 1)

        return [
            res if (res := seg.query(compress[q])) != inf else -1
            for q in queries
        ]
