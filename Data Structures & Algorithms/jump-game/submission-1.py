class Solution:
    def canJump(self, nums: List[int]) -> bool:
        if len(nums) <= 1:
            return True
            
        res = [False] * len(nums)

        for i in range(len(nums) - 2, -1, -1):
            j = i
            while j < len(nums) and j <= i + nums[i]:
                if res[j] == True or j == len(nums) - 1:
                    res[i] = True
                    break
                j += 1
        
        return res[0]

