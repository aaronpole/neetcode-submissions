class Solution:
    def longestPalindrome(self, s: str) -> str:
        t = "#" + "#".join(s) + "#"
        n = len(t)
        p = [0]*n
        l,r = 0,0
        for i in range(n):
            if i < r:
                mirror = l+r-i
                p[i] = min(r-i,p[mirror])
            while(i+p[i]+1 < n and i-p[i]-1>=0 and t[i+p[i]+1] == t[i-p[i]-1]):
                p[i] += 1
            if i + p[i] > r:
                l = i-p[i]
                r = i + p[i]
        reslen, centeridx = max((radius,i) for i,radius in enumerate(p))
        start = (centeridx-reslen)//2
        return s[start:start+reslen]


