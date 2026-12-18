class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if k <= 0:
            return False

        seen: set[int] = set()

        for idx, value in enumerate(nums):
            if value in seen:
                return True

            seen.add(value)

            if len(seen) > k:
                seen.remove(nums[idx - k])

        return False
