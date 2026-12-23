class Solution:
    def rob(self, nums: list[int]) -> int:
        #use 2 values, max with start, without start
        if len(nums)==1:
            return nums[0]
        a=(0,nums[0])
        b=(nums[1],nums[0])
        for i in range(2,len(nums)):
            var=max(a[0]+nums[i],b[0])
            if i==len(nums)-1:
                v2=max(a[1]+nums[i]-min(nums[i],nums[0]),b[1])
            else:
                v2=max(a[1]+nums[i],b[1])
            a,b=b,(var,v2)
        return max(b[0],b[1])