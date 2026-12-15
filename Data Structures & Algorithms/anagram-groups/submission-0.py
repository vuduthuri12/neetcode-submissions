class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        for word in strs:
            sort_ed = ''.join(sorted(word))

            
            if sort_ed not in freq:
                freq[sort_ed] = []

            freq[sort_ed].append(word)

        return list(freq.values())
            