class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        intervals.sort()
        order = sorted(range(len(queries)), key=queries.__getitem__)

        hp: list[tuple[int, int]] = []
        ans = [-1] * len(queries)
        i = 0
        n = len(intervals)

        for qi in order:
            q = queries[qi]
            while i < n and intervals[i][0] <= q:
                l, r = intervals[i]
                if r >= q:
                    heapq.heappush(hp, (r - l + 1, r))
                i += 1

            while hp and hp[0][1] < q:
                heapq.heappop(hp)

            if hp:
                ans[qi] = hp[0][0]

        return ans