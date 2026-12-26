class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        d1 = Counter(s)
        d2 = Counter(t)

        count = 0
        for k, v in d1.items():
            if k in d2 and v==d2[k]:
                count +=1
            else:
                return False
        
        if count == len(d2):
            return True



        