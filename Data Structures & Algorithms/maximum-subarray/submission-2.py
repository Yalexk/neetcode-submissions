class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        res, cur = float("-inf"), float("-inf")
        in_subarray = False
        for i in range(len(nums)):
            if in_subarray:
                if cur + nums[i] < 0:
                    cur = 0
                    in_subarray = False
                else:
                    cur += nums[i]
                    res = max(res, cur)
            else:
                if nums[i] > 0:
                    cur = nums[i]
                    res = max(cur, res)
                    in_subarray = True
                res = max(nums[i], res)
                
        
        return res
                


