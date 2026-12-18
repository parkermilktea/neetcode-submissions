class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in result:
                temp = [result[diff] ,i]
                return temp
            result[nums[i]] = i
            
        