class Solution:

    def dfs(self, arr:list[int], q:set, ind:int, map:dict, cost:int):
        #q acts as the stack
        if ind in q:
            return
        arr[ind-1]=min(arr[ind-1],cost)
        if ind not in map:
            return
        q.add(ind)
        for a,b in map[ind]:
            if a not in q and cost+b < arr[a-1]:
                self.dfs(arr,q,a,map,cost+b)
        q.remove(ind)
        return
        
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        #positive distance, do bfs least distance updation
        map={}
        for a,b,c in times:
            if a not in map:
                map[a]=[(b,c)]
            else:
                map[a].append((b,c)) #the tuple b,c updates direction and cost 
        arr=[float('inf') for i in range(n)]
        #start with k
        q=set()
        self.dfs(arr,q,k,map,0)
        ret=0
        for i in arr:
            if i==float('inf'):
                return -1
            ret=max(ret,i)
        return ret
