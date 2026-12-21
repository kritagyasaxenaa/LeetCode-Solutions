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
        self.inorder(root.left,ret)
        ret.append((root.val,root))
        self.inorder(root.right,ret)
        return
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        #the inorder must be sorted
        ret=[]
        self.inorder(root,ret)
        a=list(ret)
        a.sort()
        count=0
        for i in range(len(a)):
            if a[i][0]==ret[i][0]:
                continue
            else:
                ret[i][1].val=a[i][0]
                count+=1
                if count==2:
                    break
        return root