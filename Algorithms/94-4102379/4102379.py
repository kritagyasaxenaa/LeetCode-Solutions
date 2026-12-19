# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorder(self, root, ret):
        if not root:
            return
        if root.left:
            self.inorder(root.left,ret)
        ret.append(root.val)
        if root.right:
            self.inorder(root.right,ret)
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        ret=[]
        self.inorder(root,ret)
        return ret