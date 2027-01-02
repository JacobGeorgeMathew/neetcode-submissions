class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        f = 0
        output = [0] * len(nums)
        for i in nums:
            if i == 0:
                f += 1
                continue
            p = p * i

        if f > 1:
            p = 0
            return output

        if p == 0:
            return output

        if f == 1:
            output[nums.index(0)] = p
            return output
        
        for i,j in enumerate(nums):
            output[i] = int(p/j)

        return output