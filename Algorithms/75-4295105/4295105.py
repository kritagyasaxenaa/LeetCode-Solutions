class Solution:
    def sortColors(self, nums: list[int]) -> None:
        if len(nums)==1:
            return
        zero,one=0,0
        i=0
        while i<len(nums):
            if nums[i]>0:
                zero=i
                break
            i+=1
        i=zero
        while i<len(nums):
            if nums[i]>1:
                one=i
                break
            i+=1
        for i in range(len(nums)):
            if nums[i]==0 and zero<i:
                nums[i]=nums[zero]
                nums[zero]=0
                zero+=1    
            one=max(one,zero)
            if nums[i]==1 and one<i:
                nums[i]=nums[one]
                nums[one]=1
                one+=1
        