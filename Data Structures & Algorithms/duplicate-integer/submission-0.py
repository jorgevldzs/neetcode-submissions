class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique_nums = set()
        for n in nums:
            if n not in unique_nums:
                unique_nums.add(n)
            else:
                return True
        return False
