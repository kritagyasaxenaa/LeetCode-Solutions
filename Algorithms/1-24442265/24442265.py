class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map={}
        ret=[]
        for i in range(len(nums)):
            val=target-nums[i]
            if val in map:
                for k in map[val]:
                    return (k,i)
            if nums[i] in map:
                map[nums[i]].add(i)
            else:
                map[nums[i]]=set([i])
        return ret
        