class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        sorted(piles)
        lo, hi = 1, max(piles)

        while lo < hi:
            mid = (lo + hi)//2
            tot = 0
            for num in piles:
                tmp = math.ceil(num/mid)
                tot += tmp

            if tot > h: 
                lo = mid + 1
            else:
                hi = mid
            
        return lo




            




        