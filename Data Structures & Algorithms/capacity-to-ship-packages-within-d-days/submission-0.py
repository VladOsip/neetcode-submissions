class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def can_ship(capacity: int) -> bool:
            days_needed = 1
            current_load = 0

            for weight in weights:
                if current_load + weight > capacity:
                    days_needed += 1
                    current_load = 0
                    if days_needed > days:
                        return False
                current_load += weight

            return True

        low, high = max(weights), sum(weights)

        while low < high:
            mid = low + (high - low) // 2
            if can_ship(mid):
                high = mid
            else:
                low = mid + 1

        return low
