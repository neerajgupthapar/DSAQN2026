class Solution(object):
    def reverseVowels(self, s):
        arr = [] #[0,2,5,6]
        for l in range(len(s)):
            if s[l] in "aeiouAEIOU":
                arr.append(l)
        
        s=  list(s)
        left = 0 
        right = len(arr)-1
        while left< right :
            i , j = arr[left] , arr[right]
            s[i],s[j] = s[j] , s[i]
            left+=1
            right-=1
        return "".join(s)