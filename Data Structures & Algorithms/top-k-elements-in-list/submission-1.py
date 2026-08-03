class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequent_numbers = dict()
        for num in nums:
            if num not in frequent_numbers:
                frequent_numbers[num] = nums.count(num)

        
        numbers = {k: v for k, v in sorted(frequent_numbers.items(), key=lambda item: item[1], reverse=True)}
        

        max_nums = list(numbers.keys())

        return sorted(max_nums[:k])
            