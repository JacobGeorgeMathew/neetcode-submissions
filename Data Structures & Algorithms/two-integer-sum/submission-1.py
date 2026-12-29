class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        a = {}
        result = []
        for i,j in enumerate(nums) :
            diff =  target - j
            if diff in a:
                result.extend([a[diff],i])
                return result
            a[j] = i
        return result