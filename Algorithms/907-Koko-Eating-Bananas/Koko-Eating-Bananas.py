class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        #using bin search
        low=1
        high=max(piles)
        print(high,low)
        ret=[]
        flag=False
        mid=low+(high-low)//2
        while(high>=low):
            sum=0
            for i in piles:
                if i %mid==0:
                    sum+=i//mid
                else:
                    sum+=i//mid+1
            if sum<=h:
                flag=True
                ret.append(mid)
                high=mid-1                
            else:
                low=mid+1
            mid=low+(high-low)//2
        if len(ret)==0:
            return -1
        return min(ret)