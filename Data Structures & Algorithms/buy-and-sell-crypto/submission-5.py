class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        low = float("inf")
        result = 0

        for price in prices:
            if price < low:
                low = price
            result = max(result, price - low)

        return result
