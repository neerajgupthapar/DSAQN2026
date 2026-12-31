class Solution(object):
    def arrayStringsAreEqual(self, word1, word2):
        k1 = ""
        k2 = ""

        for word in word1:
            k1 += word

        for word in word2:
            k2 += word

        return k1 == k2