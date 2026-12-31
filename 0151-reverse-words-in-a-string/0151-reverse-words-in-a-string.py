class Solution(object):
    def reverseWords(self, s):
        arr= s.split()
        result = []
        for i in range(len(arr)-1, -1 , -1 ) :
            result.append(arr[i])

        return " ".join(result)    