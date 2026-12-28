class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            v = lights[i]

            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        cover = 0

        for i in range(n):
            cover += diff[i]

            if cover == 0:
                ans += 1
                cover += 1
                diff[min(n, i + 3)] -= 1

        return ans
        