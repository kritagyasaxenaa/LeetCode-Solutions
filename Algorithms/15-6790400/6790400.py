class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        s={}
        nums.sort()
        a=[]
        i=0
        while i< len(nums)-1:
            if nums[i]>0:
                break
            j=i+1
            k=len(nums)-1
            while(k>j):
                sum=nums[i]+nums[j]+nums[k]
                if(sum==0):
                    l=[nums[i],nums[j],nums[k]]
                    a.append(l)
                    j+=1
                    k-=1
                    while(j<k and nums[j]==nums[j-1]):
                        j+=1
                    while(j<k and nums[k]==nums[k+1]):
                        k-=1           
                elif sum>0:
                    k-=1
                else:
                    j+=1
            i+=1
            while(i<len(nums)-1 and nums[i]==nums[i-1]):
                i+=1
        return a