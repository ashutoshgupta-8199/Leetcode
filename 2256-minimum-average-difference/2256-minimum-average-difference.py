class Solution(object):
    def minimumAverageDifference(self, nums):
        s=sum(nums)
        m=float('inf')
        n=len(nums)
        a=0
        k=n
        for x in range(n):
            a+=nums[x]
            s-=nums[x]
            i=a//(x+1)
            if n-x-1>0: j=s//(n-x-1)
            else: j=0
            p=abs(i-j)
            if p<m:
                m=p
                if x<n: k=x
        return k