class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_len = len(nums)
        sort_nums_len = len(set(nums))
        if nums_len == sort_nums_len:
            return False
        else:
            return True