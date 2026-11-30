class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # create a min heap of size k, pop the min and pus 
        heap = []
        heapq.heapify(heap)
        i = 0
        while i < k:
            heapq.heappush(heap, nums[i])
            i += 1
        
        while i < len(nums):
            minimum = heapq.heappop(heap)
            heapq.heappush(heap, max(minimum, nums[i]))
            i += 1
        
        return heap[0]