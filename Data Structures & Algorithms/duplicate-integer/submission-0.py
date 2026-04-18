class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        main_len = len(nums)
        set_len = len(set(nums))
        if set_len == main_len:
            return False
        else: 
            return True