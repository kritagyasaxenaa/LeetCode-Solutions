class Solution:
    def dfs(self, node, graph, var,a,b,done)->bool:
        if var and node in b:
            return False
        if not var and node in a:
            return False
        done.add(node)
        if var:
            a.add(node)
        else:
            b.add(node)
        for i in graph[node]:
            if var and i in a:
                return False
            if not var and i in b:
                return False
            if i not in done:
                temp=self.dfs(i, graph, not var, a,b,done)
                if not temp: return False
        return True
        

    def isBipartite(self, graph: list[list[int]]) -> bool:
        a,b=set(),set()
        done=set()
        for i in range(len(graph)):
            if i not in done:
                temp=self.dfs(i,graph,True,a,b,done)
                if not temp:
                    done.remove(i)
                    a.remove(i)
                    var=self.dfs(i,graph,False,a,b,done)
                    if not var:
                        return False
        return True                
        