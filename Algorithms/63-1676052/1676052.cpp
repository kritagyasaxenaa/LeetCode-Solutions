class Solution {
public:
    int uniquePathsWithObstacles(vector<vector<int>>& obstacleGrid) {
        int m=obstacleGrid.size();
        int n=obstacleGrid[0].size();
         if(m==1&&m==n){
           return 1- obstacleGrid[0][0];
        }
        vector<vector<int>>grid;
        for(int i=0;i<m;i++){
            vector<int>temp(n,0);
            grid.push_back(temp);
        }
        for(int i=0;i<m;i++){
            for(int j=0;j<n;j++){
                if(obstacleGrid[i][j]==1){
                    grid[i][j]=0;
                    continue;
                }
                if(i==0&&j==0){
                    grid[i][j]=1;
                    continue;
                }
                if(i==0){
                    grid[i][j]=grid[i][j-1];
                }
                else if(j==0){
                    grid[i][j]=grid[i-1][j];
                }
                else{
                    grid[i][j]=grid[i-1][j]+grid[i][j-1];
                }
            }
        }
        return grid[m-1][n-1];
    }
};