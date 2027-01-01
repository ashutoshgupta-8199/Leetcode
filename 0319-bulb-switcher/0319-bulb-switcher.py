class Solution(object):
    def bulbSwitch(self, n):
        # l=[1]*n
        # for x in range(n):
        #     if x%2!=0: l[x]=0
        # for x in range(2,n):
        #     for y in range(x,n,x+1):
        #         if l[y]==0: l[y]=1
        #         else: l[y]=0
        # return l.count(1)
        return int(n**0.5)