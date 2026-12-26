class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        map = {}
        for i in range(len(numbers)):
            num2 = target - numbers[i]
            if num2 in map:
                return [map.get(num2)+ 1, i+1]
            map[numbers[i]] = i
