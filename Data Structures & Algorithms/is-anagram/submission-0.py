class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # create hash map for each
        # iterate through and count
        # compare hash maps?
        s_map, t_map =dict(), dict()
        for c in s:
            if c in s_map:
                s_map[c] += 1
            else:
                s_map[c] = 1

        for c in t:
            if c in t_map:
                t_map[c] += 1
            else:
                t_map[c] = 1
        return s_map == t_map