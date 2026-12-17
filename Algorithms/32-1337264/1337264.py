class Solution:
    def longestValidParentheses(self, s: str) -> int:
        ret=0
        i=len(s)-1
        n=len(s)
        st=[]
        done={}
        while i>=0:
            if s[i]==')':
                st.append(i)
                i-=1
            elif s[i]=='(':
                if st:#has a bracket
                    j=st.pop()
                    val=j-i+1
                    if j+1 in done:
                        val+=done[j+1] # to extend the current
                    ret=max(ret,val)
                    done[i]=val
                i-=1
        return ret
        