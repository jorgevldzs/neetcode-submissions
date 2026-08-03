class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = []
        indexes = []
        for i in range(len(strs)):
            anagram = []
            anagram.append(strs[i])

            if i not in indexes:
                indexes.append(i)

                for j in range(len(strs)):
                    if i != j:
                        if sorted(strs[i]) == sorted(strs[j]):
                            
                            anagram.append(strs[j])
                            indexes.append(j)
                
                
                if anagram not in anagrams:
                    anagrams.append(anagram)
        
        return anagrams
                        
