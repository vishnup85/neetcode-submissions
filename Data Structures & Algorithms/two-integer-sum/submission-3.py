class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        idx_lookup = {}
        for i in range(len(nums)):
            idx_lookup[nums[i]] = i
        
        for i in range(len(nums)):
            other_num = target - nums[i]
            if (other_num in idx_lookup) and (i!=idx_lookup[other_num]) :
                return [i, idx_lookup[other_num]]
            
