# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def valid(self, root, min, max):
        if not root:
            return True
        if root.val>=max:
            return False
        if root.val<=min:
            return False
        if root.left:
            if root.left.val>=root.val:
                return False
            if not self.valid(root.left,min,root.val):
                return False
        
        if root.right:
            if root.right.val<=root.val:
                return False
            if not self.valid(root.right,root.val,max):
                return False        
        return True

    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.valid(root,-float('inf'),float('inf'))