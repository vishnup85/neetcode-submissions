class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        groups = defaultdict(list)

        freq = {}
        for num in nums:
            freq[num] = 1+ freq.get(num, 0)

        for key, value in freq.items():
            groups[value].append(key)
        output = []
        for i in range(len(nums), 0, -1):
            if i in groups:
                output.extend(groups[i])


        return output[:k]