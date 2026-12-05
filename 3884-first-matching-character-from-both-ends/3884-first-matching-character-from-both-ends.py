class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = s.lower()

        left = 0
        right = len(s) - 1

        # Move both pointers towards the centre
        while left <= right:

            # Check if characters at both positions match
            if s[left] == s[right]:
                return left

            left += 1
            right -= 1

        # No matching characters found
        return -1
        
        