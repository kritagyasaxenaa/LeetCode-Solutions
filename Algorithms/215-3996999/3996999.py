class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap=[]
        if k>len(nums):
            return -1
        a=len(nums)-k
        for i in nums:
            heapq.heappush(heap,i,)
        for i in range(a):
            heapq.heappop(heap)
        return heapq.heappop(heap)