class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph={i:[] for i in range(1,n+1)}
        for source,dest,weight in times:
            graph[source].append((dest,weight))
        # made graph
        src=k
        min_heap=[(0,src)]
        distances={i:float('inf') for i in range(1,n+1)}
        distances[src]=0
        dis=0
        while len(min_heap):
            dist,u=heapq.heappop(min_heap)
            if dist>distances[u]: #no need to make any changes
                continue
            for v,w in graph[u]:
                new=w+dist
                if new<distances[v]:
                    distances[v]=new
                    heapq.heappush(min_heap,(new,v))
        for a,b in distances.items():
            dis=max(b,dis)
        if dis==0 or dis ==float('inf'):
            return -1
        return dis