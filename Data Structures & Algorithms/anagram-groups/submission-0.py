class Solution:
    def groupAnagrams(self, strs):
        anagram_groups = {}

        for word in strs:
            # Count characters manually
            char_count = {}
            for char in word:
                if char in char_count:
                    char_count[char] += 1
                else:
                    char_count[char] = 1

            # Convert dict to a sorted tuple of items to use as a key
            key = tuple(sorted(char_count.items()))

            # Group words by this key
            if key in anagram_groups:
                anagram_groups[key].append(word)
            else:
                anagram_groups[key] = [word]

        return list(anagram_groups.values())
