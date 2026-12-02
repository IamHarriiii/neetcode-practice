class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        frequency, result = 0, 0

        for num in nums:
            if frequency == 0:
                result = num
            
            if num == result:
                frequency += 1
            else:
                frequency -= 1

        return result