class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)
        res = float('inf')

        while lo <= hi:
            spd = (lo + hi) // 2
            tmp = 0

            for pile in piles:
                tmp += math.ceil(pile / spd)
            if tmp <= h:
                res = spd
                hi = spd - 1
            else:
                lo = spd + 1
        return res