# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self,node):
        if not node:
            return (0,0)
        ret=[node.val,node.val] #stores the max value of the subtree with node, overall max value
        a,b=(-2001,-2001),(-2001,-2001)
        if node.left:
            a=self.dfs(node.left)
            ret[0]=max(a[0]+node.val,ret[0])
            ret[1]=max(ret[1],max(a[1],ret[0]))
        if node.right:
            b=self.dfs(node.right)
            ret[0]=max(b[0]+node.val,ret[0])
            ret[1]=max(ret[1],max(b[1],ret[0]))
        ret[1]=max(ret[1],a[0]+b[0]+node.val)
        return tuple(ret)
    
    def maxPathSum(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        ret=self.dfs(root)
        return ret[1]
        