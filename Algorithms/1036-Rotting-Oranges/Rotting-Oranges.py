class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        q1,q2=deque(),deque()
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==2:
                    q1.append((i,j))
        ret=0
        s=set()
        while(len(q1)):
            i,j=q1.popleft()
            grid[i][j]=2
            if i+1<len(grid) and grid[i+1][j]==1 and (i+1,j) not in s:
                q2.append((i+1,j))
                s.add((i+1,j))
            if j+1<len(grid[0]) and grid[i][j+1]==1 and (i,j+1) not in s:
                q2.append((i,j+1))
                s.add((i,j+1))
            if i-1>=0 and grid[i-1][j]==1 and (i-1,j) not in s:
                q2.append((i-1,j))
                s.add((i-1,j))
            if j-1>=0 and grid[i][j-1]==1 and (i,j-1) not in s:
                q2.append((i,j-1))
                s.add((i,j-1))
            if len(q1)==0 and len(q2)!=0:
                print(grid)
                ret+=1
                temp=q1
                q1=q2
                q2=temp
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    return -1
        return ret