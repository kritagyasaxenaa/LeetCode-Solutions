class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        diff=[]
        for i in range(len(gas)):
            diff.append(gas[i]-cost[i])
        s=0
        i=0
        j=0
        while i < len(diff):
            if diff[i]<0:
                i+=1
                continue
            #use sliding window
            if j<=i: 
                j=i
            while j-i<len(diff) and s>=0:
                s+=diff[j%len(diff)]
                j+=1
            if s>=0:
                return i
            s-=diff[i]
            i+=1
            while i<len(diff) and diff[i]<0:
                s-=diff[i]
                s+=diff[j%len(diff)]
                i+=1
                j+=1
        return -1