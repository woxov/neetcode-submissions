class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dic = {}
        
        for index, number in enumerate(nums):
            comp = target - number
            
            if comp in num_dic:
                return [num_dic[comp], index]
            
            num_dic[number] = index