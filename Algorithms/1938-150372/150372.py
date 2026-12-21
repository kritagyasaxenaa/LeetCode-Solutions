class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count=0
        i=1
        n=len(nums)
        prev=nums[0]
        while i<n:
            if nums[i]<=prev:
                count+=(prev-nums[i]+1)
                nums[i]=prev+1
            prev=nums[i]
            i+=1
        return count