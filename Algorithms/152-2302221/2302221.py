class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        #make a list of max product and min product, min * neg >max, so max changes
        mi=[nums[0]]
        ma=[nums[0]]
        mini=nums[0]
        maxi=nums[0]
        for i in range(1, len(nums)):
            val=mini*nums[i]
            val2=maxi*nums[i]
            mini=min(val,val2)
            mini=min(mini,nums[i])
            maxi=max(val,val2)
            maxi=max(maxi,nums[i])
            mi.append(mini)
            ma.append(maxi)
        for i in ma:
            if i>maxi:
                maxi=i
        return maxi