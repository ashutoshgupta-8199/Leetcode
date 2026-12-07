class Solution(object):
    def minimumBuckets(self, hamsters):
        n = len(hamsters)
        arr = list(hamsters)
        count = 0

        for i in range(n):
            if arr[i] == 'H':

                # Already fed by the left bucket
                if i > 0 and arr[i - 1] == 'B':
                    continue

                # Place bucket on the right
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    count += 1

                # Otherwise place bucket on the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    count += 1

                # Impossible to feed
                else:
                    return -1

        return count
        