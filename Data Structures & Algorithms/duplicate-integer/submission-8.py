class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        nums.sort()
        i = 0
        while i <len(nums)-1:
            if nums[i] == nums[i+1]:
                return True
            i +=1
        return False
        # hash_set = {}
    
        # for i in nums:
        #     if i not in hash_set:
        #         hash_set[i] =  0   
        #     else:
                
        #         hash_set[i] += 1
        #         return True
        # return False
        # for i in hash_set.values():
        #     if i > 0:
        #         return True
        # return False

          



        
        