class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        if len(points)==1:
            return 0
        min_heap=[(0, (points[0][0],points[0][1]))]
        ret=0
        done=set()
        for a,b in points:
            done.add((a,b))
        while len(done) and len(min_heap):
            dist,alpha=heapq.heappop(min_heap)
            a,b=alpha[0],alpha[1]
            if (a,b) not in done:
                continue
            ret+=dist
            done.remove((a,b))
            for p,q in done:
                d=abs(a-p)+abs(b-q)
                heapq.heappush(min_heap,(d,(p,q)))
        return ret