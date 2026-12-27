import heapq


class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:
        intervals.sort()
        indexed_queries = sorted((q, i) for i, q in enumerate(queries))

        min_heap: list[tuple[int, int]] = []  
        result = [-1] * len(queries)
        interval_idx = 0
        n = len(intervals)

        for query_val, original_idx in indexed_queries:
            while interval_idx < n and intervals[interval_idx][0] <= query_val:
                left, right = intervals[interval_idx]
                heapq.heappush(min_heap, (right - left + 1, right))
                interval_idx += 1

            while min_heap and min_heap[0][1] < query_val:
                heapq.heappop(min_heap)

            if min_heap:
                result[original_idx] = min_heap[0][0]

        return result
