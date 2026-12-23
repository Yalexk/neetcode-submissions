class Solution:
    def jump(self, nums: List[int]) -> int:
        counts = [float("inf")] * len(nums)
        counts[-1] = 0
        for i in range(len(nums) - 2, -1, -1):
            j = i
            while j < len(nums) and j <= i + nums[i]:
                if counts[j] != float("inf"):
                    counts[i] = min(counts[i], counts[j] + 1)
                j += 1
        
        return counts[0]