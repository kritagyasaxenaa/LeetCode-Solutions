class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        i=0
        n=len(s)
        j=n-1-i
        while j>=i:
            if s[i]==s[j]:
                return i
            i+=1
            j-=1
        return -1