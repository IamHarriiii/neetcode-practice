class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)

        while low < high:
            hours = low + (high - low) // 2
            total_hours = sum((pile + hours - 1) // hours for pile in piles)

            if total_hours <= h:
                high = hours
            else:
                low = hours + 1
        
        return low