class Solution:
    def longestValidParentheses(self, s: str) -> int:
        ret=0
        i=len(s)-1
        n=len(s)
        st=[]
        prev=(-1,-1)
        done={}
        while i>=0:
            if s[i]==')':
                st.append((')',i))
                i-=1
            elif s[i]=='(':
                if len(st)>0:#has a bracket
                    _,j=st.pop()
                    val=j-i+1
                    if j+1 in done:
                        val+=done[j+1]
                    ret=max(ret,val)
                    done[i]=val
                i-=1
        return ret
        