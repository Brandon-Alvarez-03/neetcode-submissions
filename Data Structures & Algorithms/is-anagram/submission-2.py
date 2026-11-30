class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # put each letter count into a hash map
        # compare equality of each hash map
        # if equal return true because anagram
        # else return false
        if len(s) != len(t):
            return False
            
        dict1 = dict()
        dict2 = dict()

        for c in s:
            if c in dict1:
                dict1[c] += 1
            else:
                dict1[c] = 1
        
        for c in t:
            if c in dict2:
                dict2[c] += 1
            else:
                dict2[c] = 1

        if dict1 == dict2:
            return True
        return False