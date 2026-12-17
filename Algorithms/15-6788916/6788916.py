class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ret=[]
        n=len(nums)
        map={}
        nums.sort()
        i=0
        while i<n:
            map[nums[i]]=i
            i+=1
            while i<n and nums[i]==nums[i-1]:
                i+=1

        i=0
        done=set()
        while i<n:
            j=i+1
            while j<n:
                val=-(nums[i]+nums[j])
                if val in map:
                    a=map[val]
                    if a!=i and a!=j:
                        v=[nums[a],nums[i],nums[j]]
                        v.sort()
                        v=tuple(v)
                        if v not in done:
                            ret.append([v[0],v[1],v[2]])
                            done.add(v)
                j+=1
                while j<n and nums[j]==nums[j-1]:
                    j+=1
            i+=1
            while i<n and nums[i]<nums[i-1]:
                i+=1
        
        return ret