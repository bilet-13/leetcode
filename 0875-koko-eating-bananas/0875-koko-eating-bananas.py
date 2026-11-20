class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # 1 2 3 4 5
        # x x x o o
        #.    r l  
        left = 1
        right = max(piles)

        def can_finish(k):
            hours = 0
            for p in piles:
                hours += ceil(p / k)

            return hours <= h

        while left <= right:
            mid = (left + right) // 2

            if can_finish(mid):
                right = mid - 1
            else:
                left = mid + 1

        return left


        