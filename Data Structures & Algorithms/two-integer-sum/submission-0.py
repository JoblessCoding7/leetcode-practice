class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        targetMap = {} 
        for i, n in enumerate(nums):
            diff = target - n
            if diff in targetMap:
                return [targetMap[diff], i]
            targetMap[n] = i