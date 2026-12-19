# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self,node):
        ret=node.val #stores the max value of the subtree with node, overall max value
        a,b=-2001,-2001
        if node.left:
            a=self.dfs(node.left)
            ret=max(a+node.val,ret)
            
        if node.right:
            b=self.dfs(node.right)
            ret=max(b+node.val,ret)
        self.m=max(self.m,ret)
        self.m=max(self.m,a+b+node.val)
        return ret
    
    def maxPathSum(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        self.m=-float('inf')
        ret=self.dfs(root)
        return self.m
        