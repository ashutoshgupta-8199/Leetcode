class Solution(object):
    def longestSubarray(self, nums):
        prev = nums[0]
        segments = [0]
        started = False
        best = 1
        n = len(nums)

        # Step 1: Record boundaries where the non-decreasing order drops
        for i, num in enumerate(nums[1:], start=1):
            if num < prev:
                segments.append(i - 1)
                segments.append(i)
            prev = num
        segments.append(n - 1)

        k = len(segments)
        if k == 2:
            return n

        prev_start = -1
        prev_end = -1

        # Step 2: Evaluate single-segment extension and two-segment bridging
        for i in range(0, k, 2):
            cur_start, cur_end = segments[i], segments[i + 1]
            if (
                (prev_start != prev_end and cur_start != cur_end)
                and (
                    (cur_start + 1 != n and nums[prev_end] <= nums[cur_start + 1])
                    or (prev_end - 1 != -1 and nums[prev_end - 1] <= nums[cur_start])
                )
            ):
                best = max(best, cur_end - cur_start + prev_end - prev_start + 2)
            else:
                best = max(best, cur_end - cur_start + 2)
            prev_start, prev_end = cur_start, cur_end

        return best