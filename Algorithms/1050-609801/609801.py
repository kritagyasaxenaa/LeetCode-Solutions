# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def formTree(self,index,lis,max):
        if index[0]>=len(lis):
            return None
        a=TreeNode(lis[index[0]])
        index[0]+=1
        if index[0]>=len(lis):
            return a
        if lis[index[0]]<a.val:
            a.left=self.formTree(index,lis,a.val)
        if index[0]>=len(lis) or lis[index[0]]>=max:#either we are done or the value is for the parent
            return a
        a.right=self.formTree(index,lis,max)
        return a

    def bstFromPreorder(self, preorder: list[int]) -> TreeNode | None:
        #based on value, if next<val: it is the left, if it is higher but lesser than the parent: it is right, else return to the parent and use max for knowing the value of the parent
        index=[0]
        return self.formTree(index,preorder,float('inf'))