# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def distanceK(self, root: TreeNode, target: TreeNode, k: int) -> List[int]:
        #create a graph using adjacency matrix and the solve it like a graph
        map={}
        st=[root]
        while len(st): #using dfs to construct a graph
            a=st.pop()
            print(a.val)
            if not a:
                continue
            if a.left:
                st.append(a.left)
                if a not in map:
                    map[a]=set([a.left])
                else:
                    map[a].add(a.left)
                if a.left not in map:
                    map[a.left]=set([a])
                else:
                    map[a.left].add(a)
            if a.right:
                st.append(a.right)
                if a not in map:
                    map[a]=set([a.right])
                else:
                    map[a].add(a.right)
                if a.right not in map:
                    map[a.right]=set([a])
                else:
                    map[a.right].add(a)
        done=set()
        q=deque([target])
        done.add(target)
        q2=deque()
        count=0
        while len(q) and count<k:
            a=q.pop()
            if a not in map:
                if len(q)==0:
                    count+=1
                    q,q2=q2,q
                    if count==k:
                        break
                continue
            for i in map[a]:
                if i not in done:
                    q2.append(i)
                    done.add(i)
            if len(q)==0:
                count+=1
                q,q2=q2,q
                if count==k:
                    break
        ret=[]
        for i in q:
            ret.append(i.val)
        return ret