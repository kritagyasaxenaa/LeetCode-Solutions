class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        map={}
        ret=set()
        n=len(nums)
        n=n//3
        for i in nums:
            if i not in map:
                map[i]=1
            else:
                map[i]+=1
            if map[i]>n and i not in ret:
                ret.add(i)
        ret=list(ret)
        return ret
