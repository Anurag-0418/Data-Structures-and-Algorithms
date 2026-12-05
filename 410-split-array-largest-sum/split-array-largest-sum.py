class Solution:
    def checker(self, nums: list[int], mid: int) -> int:
        count = 0
        total = 0
        for i in nums:
            if total + i > mid:
                count += 1
                total = 0
            total += i
        return count + 1
            
    def splitArray(self, nums: list[int], k: int) -> int:
        if k > len(nums):
            return - 1 
        low = max(nums)
        high = sum(nums)
        while low <= high:
            mid = low + (high - low) // 2
            if self.checker(nums, mid) <= k:
                high = mid - 1
            else:
                low = mid + 1
        return low
        