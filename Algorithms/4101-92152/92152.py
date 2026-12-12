class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        for i in range(len(nums)):
            nums[i]=abs(nums[i])
        nums.sort(reverse=True)
        product=1
        product=product*nums[0]*nums[1]*pow(10,5)
        return product