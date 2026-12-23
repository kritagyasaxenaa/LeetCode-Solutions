class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap=[]
        if k>len(nums):
            return -1
        for i in nums:
            heapq.heappush_max(heap,i,)
        for i in range(k-1):
            heapq.heappop_max(heap)
        return heapq.heappop_max(heap)