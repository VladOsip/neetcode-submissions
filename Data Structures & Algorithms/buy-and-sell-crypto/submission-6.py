class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low = 1_000_000_000
        best = 0

        for p in prices:
            if p < low:
                low = p
            elif (diff := p - low) > best:
                best = diff

        return best
