class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        #Create a dictionary where you have the key as the original word and value as the sorted word

        groups = defaultdict(list)  # sorted word -> list of original words

        for word in strs:
            key = "".join(sorted(word))
            groups[key].append(word)

        return list(groups.values())
        

