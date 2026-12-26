class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        items = set(nums)
        max_len = 0
        for num in items:
            if (num -1) not in items:
                current = num
                length = 1
    
                while current + 1 in items:
                    current +=1
                    length +=1

                max_len = max(max_len, length)

        return max_len

        




        
        