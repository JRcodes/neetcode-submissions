class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tracker = {}
        for i,num in enumerate(nums):
            diff = target - num
            if diff in tracker:
                return [tracker[diff], i]
            else:
                tracker[num] = i