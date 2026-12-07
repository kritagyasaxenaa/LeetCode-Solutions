class Solution:
    def swimInWater(self, heights: list[list[int]]) -> int:
        #minimum time is equivalent to the highest height in the path, find the path with the minimum max height
        m,n=len(heights),len(heights[0])
        graph={}
        src=(0,0)
        distances={} #max height in the path
        for i in range(m):
            for j in range(n):
                distances[(i,j)]=float('inf')
                graph[(i,j)]=[]
                if i-1>=0:
                    graph[(i,j)].append((i-1,j))
                if j-1>=0:
                    graph[(i,j)].append((i,j-1))
                if i+1<m:
                    graph[(i,j)].append((i+1,j))
                if j+1<n:
                    graph[(i,j)].append((i,j+1))         
        min_heap=[(heights[0][0],(0,0))]
        while len(min_heap):
            w,u=heapq.heappop(min_heap)
            if w>distances[u]:
                continue
            distances[u]=w
            if u==(m-1,n-1): 
                return w
            for a in graph[u]:
                new=max(w,heights[a[0]][a[1]])
                new=min(distances[a],new)
                if new<distances[a]:
                    distances[a]=new
                    heapq.heappush(min_heap,(new,a))
        return distances[(m-1,n-1)]