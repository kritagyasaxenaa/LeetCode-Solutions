class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n=len(nums)-1
        for j in range(k):
            update=nums.copy()
            if nums[0]<=nums[1]:
                update[0]-=1
            for i in range(1,n):
                if nums[i]>nums[i-1]:
                    update[i]+=1
                if nums[i]<=nums[i+1]:
                    update[i]-=1
            if nums[n] > nums[n-1]:
                update[n]+=1
            nums=update
        return nums
        