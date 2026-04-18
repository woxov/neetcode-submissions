class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        value1 = len(nums)
        value2 = len(set(nums))
        if value1 == value2:
            return False
        else:
            return True