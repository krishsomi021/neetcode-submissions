class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #Create a dictionary where you have the key as the original word and value as the sorted word

        sorted_versions = {}

        for word in strs:
            sorted_versions[word] = "".join(sorted(word))

        
        groups = {}

        for word in strs:
            sorted_word = sorted_versions[word]
            if sorted_word not in groups:
                groups[sorted_word] = []
            groups[sorted_word].append(word)
        
        return list(groups.values())