class Solution:

    def dfs(self, node, map, done, st):
        if node in st:
            return False
        if node in done:
            return True
        if node not in map:
            done.add(node)
            return True
        st.add(node)
        for i in map[node]:
            if i in st:
                return False
            temp=self.dfs(i,map,done,st)
            if not temp:
                return False
        st.remove(node)
        done.add(node)
        return True

    def canFinish(self, numCourses: int, prereq: list[list[int]]) -> bool:
        map={}
        for a,b in prereq:
            if a not in map:
                map[a]=[b]
            else:
                map[a].append(b)
        done=set()
        st=set()
        for i in range(numCourses):
            if i not in done:
                a=self.dfs(i,map,done,st)
                if not a: return False
        return True