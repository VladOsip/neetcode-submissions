class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        if not nums or k <= 0:
            return []

        window_indices: deque[int] = deque()  
        result: list[int] = []

        for r, value in enumerate(nums):
            while window_indices and nums[window_indices[-1]] < value:
                window_indices.pop()

            window_indices.append(r)

            if window_indices[0] <= r - k:
                window_indices.popleft()

            if r >= k - 1:
                result.append(nums[window_indices[0]])

        return result