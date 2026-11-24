class Solution:

    def subarraySum(self, nums: List[int], k: int) -> int:
        low=0
        high=0
        count=0
        sum=0
        sum_list={0:1}
        ret=[0]
        while high<len(nums):
            sum+=nums[high]
            a=sum-k
            if a in sum_list:
                count+=sum_list[a]
            if sum in sum_list:
                sum_list[sum]+=1
            else:
                sum_list[sum]=1
            high+=1
        print(sum_list)
        return count