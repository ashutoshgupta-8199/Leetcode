class Solution(object):
    def arrayChange(self, nums, operations):
        pos = {}

        for i, num in enumerate(nums):
            pos[num] = i

        for old, new in operations:
            index = pos[old]
            nums[index] = new

            pos[new] = index
            del pos[old]

        return nums