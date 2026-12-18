class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement = {}
        for i in range(len(nums)):
            if target - nums[i] in complement:
                return [min(i, complement[target-nums[i]]), max(i, complement[target-nums[i]])]
            else:
                complement[nums[i]] = i