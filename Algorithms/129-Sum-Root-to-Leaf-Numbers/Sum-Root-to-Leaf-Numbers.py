# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

    def dfs(self, curr, nums, root):
        if not root:
            return

        if not root.left and not root.right:    
            curr.append(str(root.val))   
            a="".join(curr)
            a=int(a)
            nums.append(a)
            curr.pop()
            return
        
        curr.append(str(root.val))
        if root.left:
            self.dfs(curr,nums,root.left)
        if root.right:
            self.dfs(curr,nums,root.right)
        curr.pop()
        return



    def sumNumbers(self, root: TreeNode | None) -> int:
        nums=[]
        curr=[]
        #do dfs add each to nums
        self.dfs(curr,nums,root)
        ret=0
        for i in nums:
            ret+=i
        return ret