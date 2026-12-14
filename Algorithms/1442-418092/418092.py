class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        if len(connections)<n-1:
            return -1
        graph={}#use dfs for the number of connected components, jitne components utne connections
        nodes=set()
        for a,b in connections:
            if a in graph:
                graph[a].append(b)
            else:
                graph[a]=[b]
            if b in graph:
                graph[b].append(a)
            else:
                graph[b]=[a]
            nodes.add(a)
            nodes.add(b)
        done=set()
        #perform dfs to count connected components
        isolated=n-len(nodes) #number of single systems
        count=0
        for a,l in graph.items():
            if a in done:
                continue
            st=[a]
            count+=1
            while len(st):
                temp=st.pop()
                for i in graph[temp]:
                    if i in done:
                        continue
                    else:
                        done.add(i)
                        st.append(i)
        return isolated+count-1
                

        