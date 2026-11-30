class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        k = set(nums)
        j = 0
        for i in k:
            if (i-1) not in k:
                current = i
                c_lenght = 1
                while (current +1) in k:
                    current +=1
                    c_lenght +=1
                j = max(j,c_lenght)
        return j
            