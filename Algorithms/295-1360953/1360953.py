class MedianFinder:

    def __init__(self):
        self.minheap=[]
        self.maxheap=[]

    def addNum(self, num: int) -> None:
        heapq.heappush(self.minheap,num)

        while len(self.minheap)>len(self.maxheap):
            heapq.heappush_max(self.maxheap, heapq.heappop(self.minheap))
        while len(self.maxheap)>len(self.minheap):
            heapq.heappush(self.minheap, heapq.heappop_max(self.maxheap))
    
    def findMedian(self) -> float:
        if len(self.minheap)>len(self.maxheap):
            ret=heapq.heappop(self.minheap)
            heapq.heappush(self.minheap,ret)
            return ret
        a=heapq.heappop(self.minheap)
        b=heapq.heappop_max(self.maxheap)
        ret=(a+b)/2
        heapq.heappush(self.minheap, a)
        heapq.heappush_max(self.maxheap,b)
        return ret


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()