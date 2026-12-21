class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        s = 0
        left = 0
        right = 0
        target = sum(nums) - x

        min_ops = float('inf')

        while right < len(nums):
            s += nums[right]
            while s > target and left <= right:
                s -= nums[left]
                left += 1
            if s == target:
                min_ops = min(min_ops, len(nums) - (right - left + 1))
            right += 1
        return min_ops if min_ops != float("inf") else -1

