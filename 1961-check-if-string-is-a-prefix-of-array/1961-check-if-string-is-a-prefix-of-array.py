class Solution(object):
    def isPrefixString(self, s, words):
        k = ""

        for i in words:
            k+=i

            if k==s:
                return True
            
            if len(k)>= len(s):
                return False
        return False

        