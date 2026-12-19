class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        n=""
        for w in words:
            n+=w
            if n==s:
                return True
        return False
        
        