class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        #multisource bfs
        q=deque()
        q2=deque()
        m,n=len(grid),len(grid[0])
        done=set()
        for i in range(m):
            for j in range(n):
                if grid[i][j]&1 and i==0 :
                    q.append((i,j))
                    done.add((i,j))
                elif grid[i][j]&4 and i==m-1 :
                    q.append((i,j))
                    done.add((i,j))
                elif grid[i][j]&8 and j==0 :
                    q.append((i,j))
                    done.add((i,j))
                elif grid[i][j]&2 and j==n-1 :
                    q.append((i,j))
                    done.add((i,j))
        if len(q)==0:
            return -1 #no entry point
        count=1
        while len(q):
            a,b=q.popleft()
            if a==target[0] and b==target[1]:
                return count
            if grid[a][b]&1:
                i=a-1
                j=b
                if i>=0 and i<m and j>=0 and j<n and (i,j) not in done:
                    done.add((i,j))
                    q2.append((i,j))
            if grid[a][b]&4:
                i=a+1
                j=b
                if i>=0 and i<m and j>=0 and j<n and (i,j) not in done:
                    done.add((i,j))
                    q2.append((i,j))
            if grid[a][b]&2:
                i=a
                j=b+1
                if i>=0 and i<m and j>=0 and j<n and (i,j) not in done:
                    done.add((i,j))
                    q2.append((i,j))
            if grid[a][b]&8:
                i=a
                j=b-1
                if i>=0 and i<m and j>=0 and j<n and (i,j) not in done:
                    done.add((i,j))
                    q2.append((i,j))
            if len(q)==0:
                q=q2.copy()
                q2=deque()
                count+=1           
        return -1