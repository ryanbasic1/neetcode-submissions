class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # dic= {}
        # k = 0
        # while k < len(nums):
        #     if nums[k] in dic:
        #         dic[nums[k]] +=1
        #     else:
        #         dic[nums[k]] = 1
        #     k +=1
        # return any(v > 1 for v in dic.values())
        return len(set(nums)) != len(nums)



        
        