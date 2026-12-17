class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        #kadane's algorithm
        m=-float("inf")
        sum=0
        for i in nums:
            sum+=i
            val=sum
            if sum<=0:
                val=max(sum,i)
                sum=0
            m=int(max(val,m))
        return m