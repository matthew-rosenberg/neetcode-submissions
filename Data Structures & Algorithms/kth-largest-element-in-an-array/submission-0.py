from heapq import heapify, heappop
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums = [i * -1 for i in nums]
        heapify(nums)
        for i in range(k - 1):
            val = heappop(nums)
        return heappop(nums) * -1