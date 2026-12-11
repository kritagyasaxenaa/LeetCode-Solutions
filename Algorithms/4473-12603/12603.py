class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        #multisource bfs
        graph={}
        q=deque()
        q2=deque()
        m,n=len(grid),len(grid[0])
        done={}
        for i in range(m):
            for j in range(n):
                graph[(i,j)]=[]
                if grid[i][j]&1:
                    graph[(i,j)].append((-1,0))
                    if i==0 and (i,j) not in done:
                        q.append((i,j))
                        done[(i,j)]=True
                if grid[i][j]&4:
                    graph[(i,j)].append((1,0))
                    if i==m-1 and (i,j) not in done:
                        q.append((i,j))
                        done[(i,j)]=True
                if grid[i][j]&8:
                    graph[(i,j)].append((0,-1))
                    if j==0 and (i,j) not in done:
                        q.append((i,j))
                        done[(i,j)]=True
                if grid[i][j]&2:
                    graph[(i,j)].append((0,1))
                    if j==n-1 and (i,j) not in done:
                        q.append((i,j))
                        done[(i,j)]=True
        if len(q)==0:
            return -1 #no entry point
        count=1
        while len(q):
            a,b=q.popleft()
            if a==target[0] and b==target[1]:
                return count
            # all a,b are in graph, though the list can be empty
            for i,j in graph[(a,b)]:
                i=a+i
                j=b+j
                if i<0 or i>=m or j<0 or j>=n or (i,j) in done:
                    continue
                done[(i,j)]=True
                q2.append((i,j))
            if len(q)==0:
                q=q2.copy()
                q2=deque()
                count+=1           
        return -1