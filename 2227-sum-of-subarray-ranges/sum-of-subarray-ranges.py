class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        for l, first in enumerate(nums):
            lo = hi = first
            for r in range(l + 1, len(nums)):
                lo = min(lo, nums[r])
                hi = max(hi, nums[r])
                ans += hi - lo
        return ans