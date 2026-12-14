class Solution:
    def getMst(self, n, edges)->float:
        mst=0
        graph={}
        temp=-1
        for u,v,w in edges:
            temp=u
            if u in graph:
                graph[u].append((w,v))
            else:
                graph[u]=[(w,v)]
            if v in graph:
                graph[v].append((w,u))
            else:
                graph[v]=[(w,u)]
        done=set()
        if temp==-1:
            return float('inf')
        min_heap=[(0,temp)]
        while len(min_heap):
            w,u=heapq.heappop(min_heap)
            if u in done:
                continue
            mst+=w
            done.add(u)
            for w2,v in graph[u]:
                if v in done:
                    continue
                heapq.heappush(min_heap,(w2,v))
        if len(done)!=n:
            return float('inf')
        return mst
    def getPseudo(self, n, edges, edge)->float:
        graph={}
        temp=-1
        for u,v,w in edges:
            temp=u
            if u in graph:
                graph[u].append((w,v))
            else:
                graph[u]=[(w,v)]
            if v in graph:
                graph[v].append((w,u))
            else:
                graph[v]=[(w,u)]
        a,b,c=edge
        done=set()
        mst=c
        min_heap=[(0,a),(0,b)]
        while len(min_heap):
            w,u=heapq.heappop(min_heap)
            if u in done:
                continue
            mst+=w
            done.add(u)
            for w2,v in graph[u]:
                if v in done:
                    continue
                heapq.heappush(min_heap,(w2,v))
        if len(done)!=n:
            return float('inf')
        return mst
        
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: list[list[int]]) -> list[list[int]]:
        edge=set()
        for a,b,c in edges:
            edge.add((a,b,c))
        ret=[[],[]]
        mini=self.getMst(n,edge)
        for i in range(len(edges)):
            a,b,c=edges[i]
            edge.remove((a,b,c))
            mst=self.getMst(n,edge)
            if mst>mini:
                ret[0].append(i)
                edge.add((a,b,c))
                continue
            edge.add((a,b,c))
            var=(a,b,c)
            mst=self.getPseudo(n,edge,var)
            if mst==mini:
                ret[1].append(i)
        return ret


