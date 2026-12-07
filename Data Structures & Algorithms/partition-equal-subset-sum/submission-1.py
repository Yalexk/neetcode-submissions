class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 == 1:
            return False
        
        target = sum(nums) // 2

        sums = set()
        sums.add(0)

        for num in nums:
            temp = []
            for s in sums:
                res = s + num
                if res == target:
                    return True
                
                temp.append(res)
            
            sums.update(temp)
        
        if target in sums:
            return True
        
        return False



