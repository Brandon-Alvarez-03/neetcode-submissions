class Solution:
    def groupAnagrams(self, strs):
        # # initialize a dict to store anagram groups
        # # the key will be a tuple representing the character counts made from k, v pairs
        # # the value will be a list containing the words that match the dict makeup
        # # ultimately we will return anagram_groups.values()
        # anagram_groups = {}

        # # basically implement the check doubles algorithm without final check
        # for word in strs:
        #     # Count characters manually
        #     char_count = {}
        #     for char in word:
        #         if char in char_count:
        #             char_count[char] += 1
        #         else:
        #             char_count[char] = 1

        #     # Convert dict to a sorted tuple of items to use as a key
        #     # sorting it makes it comparible uniformly
        #     key = tuple(sorted(char_count.items()))

        #     # do a check for existence
        #     # Group words by this key
        #     if key in anagram_groups:
        #         anagram_groups[key].append(word)
        #     else:
        #         anagram_groups[key] = [word]
        # # return a list of the vlaues only, each value is its own sublist
        # return list(anagram_groups.values())
        anagram_groups = {}

        for word in strs:
            char_count = {}
            for char in word:
                if char in char_count:
                    char_count[char] += 1
                else:
                    char_count[char] = 1

            #convert that dict into a sorted tuple that serves as the key, has to be sorted so easier to add the words to the sublist
            key = tuple(sorted(char_count.items()))

            if key in anagram_groups:
                anagram_groups[key].append(word)
            else:
                anagram_groups[key] = [word]

        return list(anagram_groups.values())