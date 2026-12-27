import heapq


class MedianFinder:
    def __init__(self) -> None:
        self.small: list[int] = []
        self.large: list[int] = []

    def addNum(self, num: int) -> None:
        if self.large and num > self.large[0]:
            heapq.heappush(self.large, num)
        else:
            heapq.heappush_max(self.small, num)

        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop_max(self.small)
            heapq.heappush(self.large, val)
        elif len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush_max(self.small, val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(self.small[0])
        if len(self.large) > len(self.small):
            return float(self.large[0])
        return (self.small[0] + self.large[0]) / 2.0
