class Solution(object):
    def friendRequests(self, n, restrictions, requests):
        """
        :type n: int
        :type restrictions: List[List[int]]
        :type requests: List[List[int]]
        :rtype: List[bool]
        """
        parent = list(range(n))

        def find(x):
            # iterative find with path compression
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        result = []
        for u, v in requests:
            ru, rv = find(u), find(v)

            if ru == rv:                 # already in the same component
                result.append(True)
                continue

            ok = True
            for x, y in restrictions:
                rx, ry = find(x), find(y)
                # merging ru and rv would join x and y
                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    ok = False
                    break

            if ok:
                parent[ru] = rv          # merge components
            result.append(ok)

        return result
        