class Solution:

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        final_list = defaultdict(list)

        for word in strs:
            freq = [0]*26
            for ch in word:
                freq[ord(ch) - ord('a')] +=1

            key = tuple(freq)
            final_list[key].append(word)
        
        return list(final_list.values())
            
            
            



            
 