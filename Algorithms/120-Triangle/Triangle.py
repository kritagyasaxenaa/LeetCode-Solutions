class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        sum=0
        ind =0
        #bottom up
        i=len(triangle)-2
        while i>=0:
            for a,b in enumerate(triangle[i]):
                mi=triangle[i+1][a]
                if a+1<len(triangle[i+1]):
                    mi=min(mi,triangle[i+1][a+1])
                triangle[i][a]+=mi
            i-=1
        return triangle[0][0]
