class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        nums.sort()
        count=1
        for i in range(1,len(nums)):
            if nums[i]==nums[i-1]:
                count+=1
            else:
                if count==3:
                    count=1
                else:
                    return nums[i-1]
        return nums.pop()