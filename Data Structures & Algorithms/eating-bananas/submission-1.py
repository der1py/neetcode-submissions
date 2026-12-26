class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        min_spd = 1
        max_spd = max(piles)
        last_accepted = min_spd

        while (min_spd <= max_spd):
            med_spd = int((min_spd + max_spd) / 2)
            req_hrs = 0
            for i in range(len(piles)):
                req_hrs += max(1, math.ceil(piles[i] / med_spd))
            if (req_hrs > h):
                min_spd = med_spd + 1
            else:
                max_spd = med_spd - 1
                last_accepted = med_spd

        return last_accepted
