class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        max_value = 0

        for pile in piles:
            max_value = max(pile, max_value)
        
        left = 1
        right = max_value

        while left < right:

            middle = (left + right) // 2

            current_sum = 0
            for pile in piles:
                current_sum += math.ceil(pile / middle)
            
            if current_sum <= h:
                right = middle
            else:
                left = middle + 1
        
        return left





