class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tracker = {}
        for j in range(len(nums)):
            sub = target - nums[j]
            if tracker.get(sub) is not None:
                idxs = [tracker[sub], j]
                return idxs
            else:
                num = nums[j]
                tracker[num] = j