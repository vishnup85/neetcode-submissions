class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        left_arr = []
        right_arr = []
        for i in range(len(nums)):
            if i == 0:
                p=1
            else:
                p *= nums[i -1 ]
            left_arr.append(p)

        q = 1
        for i in range(len(nums)-1,-1,-1):
            if i == len(nums)-1:
                q=1
            else:
                q *= nums[i +1]
            right_arr.append(q)
        right_arr.reverse()

        result = []
        for i in range(len(nums)):
            result.append(left_arr[i] * right_arr[i])

        return result