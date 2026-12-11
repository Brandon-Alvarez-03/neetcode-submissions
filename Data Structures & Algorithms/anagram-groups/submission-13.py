class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tracker = {}

        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word in tracker:
                tracker[sorted_word].append(word)
            else:
                tracker[sorted_word] = [word]
        return [sublist for sublist in tracker.values()]
        
