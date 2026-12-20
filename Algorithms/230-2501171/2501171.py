# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kth(self, root, arr):
        if not root:
            return None
        a=self.kth(root.left,arr)
        if a:    
            return a
        arr[0]-=1
        if arr[0]==0:
            return root
        a=self.kth(root.right,arr)
        if a:
            return a
        return None
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        #kth value in the inorder traversal
        arr=[k]
        return self.kth(root,arr).val