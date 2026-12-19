# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def dfs(self,node)->tuple[int]:
        if not node:
            return (-1,-1)
        if not node.left and not node.right:
            return (0,0)
        ret=[0,0] #depth, max diameter
        a,b=0,0
        if node.left:
            temp=self.dfs(node.left)
            a=max(a,temp[0])
            a+=1
            ret[1]=max(ret[1],temp[1])
        if node.right:
            temp=self.dfs(node.right)
            b=max(b,temp[0])
            b+=1
            ret[1]=max(ret[1],temp[1])
        ret[0]=max(a,b)
        ret[1]=max(ret[1],a+b)
        return tuple(ret)
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #each node, perform dfs and store the sum of the leftmost depth and the rightmost depth
        if not root:
            return 0
        ret=self.dfs(root)
        return ret[1]
        
        