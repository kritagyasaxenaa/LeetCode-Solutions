class Solution:
    def dfs(self,i,j, grid):
        if grid[i][j]=="0":
            return
        if grid[i][j]==-1:
            return
        grid[i][j]=-1
        if i+1<len(grid) and grid[i+1][j]=="1":
            self.dfs(i+1,j,grid)
        if j+1<len(grid[0]) and grid[i][j+1]=="1":
            self.dfs(i,j+1,grid)
        if i-1>=0 and grid[i-1][j]=="1":
            self.dfs(i-1,j,grid)
        if j-1>=0 and grid[i][j-1]=="1":
            self.dfs(i,j-1,grid)
        return

    def numIslands(self, grid: List[List[str]]) -> int:
        #return the number of connected components
        count=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=="1":
                    var=self.dfs(i,j,grid)
                    count+=1
        return count