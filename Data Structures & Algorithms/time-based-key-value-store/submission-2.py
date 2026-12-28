class TimeMap:
    # key: item
    # values: tuple (time, value)
    
    # set: add item map time->val - O(1)
    # get: BS for time <= target - O(log n)

    def __init__(self):
        self.items = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        it = self.items.get(key, [])
        it.append([timestamp, value])
        self.items[key] = it

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.items:
            return ""
        
        low = 0
        high = len(self.items[key]) - 1
        last = -6767

        while (low <= high):
            mid = (low + high) // 2

            if (self.items[key][mid][0] > timestamp):
                high = mid - 1
            elif (self.items[key][mid][0] <= timestamp):
                low = mid + 1
                last = mid

        if (last == -6767):
            return ""
        return self.items[key][last][1]
