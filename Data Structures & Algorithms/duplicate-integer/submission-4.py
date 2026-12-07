class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        un_nums = set()

        for n in nums:
            if n not in un_nums:
                un_nums.add(n)
            else:
                return True
        
        return False

