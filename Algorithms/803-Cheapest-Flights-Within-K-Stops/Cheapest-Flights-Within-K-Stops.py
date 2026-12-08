class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        #bfs based
        graph={}
        for u,v,w in flights:
            if u not in graph:
                graph[u]=[(v,w)]
            else:
                graph[u].append((v,w))
        q=deque([(src,0)])
        q2=deque()
        dist=-1
        distances=[float('inf') for i in range(n)]
        while len(q) and dist<=k:
            u,w=q.popleft()
            distances[u]=min(distances[u],w)
            if u not in graph or u==dst:
                if len(q)==0:
                    dist+=1
                    q=q2.copy()
                    q2=deque()
                continue
            for v,c in graph[u]:
                if c+w<distances[v]:
                    q2.append((v,c+w))
            if len(q)==0:
                dist+=1
                temp=q
                q=q2.copy()
                q2=temp
        if distances[dst]==float('inf'):
            return -1
        return distances[dst]