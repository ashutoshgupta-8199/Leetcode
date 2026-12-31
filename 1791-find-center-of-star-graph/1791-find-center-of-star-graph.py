class Solution(object):
    def findCenter(self, edges):
        # n=len(edges)
        # for x in edges:
        #         a,b=0,0
        #         for y in range(n):
        #             if x[0] in edges[y]: a+=1
        #             if x[1] in edges[y]: b+=1
        #         if a==n: return x[0]
        #         elif b==n: return x[1]
        a,b=0,0
        p,q=edges[0][0],edges[0][1]
        for x in edges:
            if x[0]==p: a+=1
            if x[1]==q: b+=1
        return p if a>b else q