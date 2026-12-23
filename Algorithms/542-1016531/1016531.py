class Solution:
    def updateMatrix(self, mat: list[list[int]]) -> list[list[int]]:
        a=[[i for i in range(len(mat[0]))] for j in range(len(mat))]
        q=deque()
        for i in range(len(a)):
            for j in range(len(a[0])):
                if mat[i][j]==0:
                    a[i][j]=0
                    q.append((i,j))
        #multisource bfs from each zero
        q2=deque()
        count=0
        while len(q):
            i,j=q.popleft()
            a[i][j]=count
            if i+1<len(mat) and mat[i+1][j]==1:
                mat[i+1][j]=0
                q2.append((i+1,j))

            if j+1<len(mat[0]) and mat[i][j+1]==1:
                mat[i][j+1]=0
                q2.append((i,j+1))

            if i-1>=0 and mat[i-1][j]==1:
                mat[i-1][j]=0
                q2.append((i-1,j))

            if j-1>=0 and mat[i][j-1]==1:
                mat[i][j-1]=0
                q2.append((i,j-1))

            if len(q)==0:
                count+=1
                q,q2=q2,q
        return a