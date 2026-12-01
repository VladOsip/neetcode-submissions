class Solution:
    def rob(self, nums: List[int]) -> int:
        if not nums:
            return 0
        if len(nums)==1:
            return nums[0]
            
        def helper(nums):
            val1 = 0
            val2 = 0

            for num in nums:
                temp = max(num+val1,val2)
                val1 = val2
                val2 = temp
            
            return val2

        return max(helper(nums[1:]),helper(nums[:-1]))