class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
    #    for i in range(len(nums)):
    #     for j in range(1+i,len(nums)):
    #         if nums[i] + nums[j] == target:
    #             return [i,j]
        result = {}
        for i in range(len(nums)):
            compliment = target - nums[i]
            if compliment in result:
                return [result[compliment],i]
            result[nums[i]] = i
