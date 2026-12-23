class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        #bfs
        val=image[sr][sc]
        q=[(sr,sc)]
        ind=0
        done=set([(sr,sc)])
        while ind<len(q):
            i,j=q[ind]
            ind+=1
            image[i][j]=color
            if i+1<len(image) and (i+1,j) not in done and image[i+1][j]==val:
                q.append((i+1,j))
                done.add((i+1,j))
            if j+1<len(image[0]) and (i,j+1) not in done and image[i][j+1]==val:
                q.append((i,j+1))
                done.add((i,j+1))
            if i-1>=0 and (i-1,j) not in done and image[i-1][j]==val:
                q.append((i-1,j))
                done.add((i-1,j))
            if j-1>=0 and (i,j-1) not in done and image[i][j-1]==val:
                q.append((i,j-1))
                done.add((i,j-1))
        return image