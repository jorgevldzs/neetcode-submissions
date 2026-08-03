class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement = dict()

        for i in range(len(nums)):

            if nums[i] in complement.keys():
                return [complement.get(nums[i]), i]
            complement[target - nums[i]] = i
