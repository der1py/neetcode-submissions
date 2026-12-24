import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # iterate through, add elements to heap
        # peek top element for max
        # maintain some count idk?? cuz window could move past it
        # removing an element is O(n), adding is logn
        # wat ab remove last added element :O could be O(1) or logn?
        # count in hash map and remove when the shit leaves o of log n

        freq = {}
        h = []
        ans = []

        for i in range(0, k):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
            heapq.heappush(h, -nums[i])
        
        ans.append(-h[0])

        for i in range(k, len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1
            freq[nums[i - k]] -= 1
            heapq.heappush(h, -nums[i])
            # if (nums[i - k] == -h[0]):
            #     heapq.heappop(h)
            while (freq[-h[0]] == 0):
                heapq.heappop(h)

            ans.append(-h[0])
        
        return ans