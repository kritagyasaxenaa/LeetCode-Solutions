# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        a=min(p.val,q.val)
        b=max(p.val,q.val)
        var=root
        while True:
            val=var.val
            if a<=val and b>=val:
                return var
            if a<val and b<val:
                var=var.left
            else:
                var=var.right
        return None