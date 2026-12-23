class Solution(object):
    def appealSum(self, s):

        prev = -1
        ans = 0
        dictt = {}
        total = 0

        for i in range(len(s)):

            if s[i] not in dictt:

                prev = -1

            else:

                prev = dictt[s[i]]

            total += i-prev
            dictt[s[i]]=i

            ans += total

        return ans