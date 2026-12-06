class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        count_s, count_t = [0] * 26, [0] * 26
       
        for c in s:
            index = ord(c)- ord('a')
            count_s[index] += 1
        
        for c in t:
            index = ord(c) - ord('a')
            count_t[index] += 1
        
        return count_s == count_t

        



        