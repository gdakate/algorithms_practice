class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left =0
        while left < len(nums):
            if nums[left]==target:
                return left
            left+=1
        return -1