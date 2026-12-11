#KN
class Solution(object):
    def canMakeSubsequence(self, s, t):
        n = len(s)
        m = len(t)
        INF = m + 1
        prefix = [-1] * (n + 1)
        suffix = [m] * (n + 1)
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                prefix[i + 1] = INF
            else:
                prefix[i + 1] = j
                j += 1
        if prefix[n] != INF:
            return True
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                suffix[i] = -1
            else:
                suffix[i] = j
                j -= 1
        for i in range(n):
            left = prefix[i]
            right = suffix[i + 1]

            if left != INF and right != -1:
                if left + 1 < right:
                    return True
        return False
        