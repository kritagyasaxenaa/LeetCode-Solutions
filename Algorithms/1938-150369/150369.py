class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count=0
        i=1
        n=len(nums)
        while i<n:
            if nums[i]<=nums[i-1]:
                count+=(nums[i-1]-nums[i]+1)
                nums[i]=nums[i-1]+1
            i+=1
        return count