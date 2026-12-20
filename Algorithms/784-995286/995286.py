# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        var=TreeNode(val)
        if not root:
            return var
        a=root
        while True:
            if a.val>val:
                if a.left:
                    a=a.left
                else:
                    a.left=var
                    break
            else:
                if a.right:
                    a=a.right
                else:
                    a.right=var
                    break
        return root