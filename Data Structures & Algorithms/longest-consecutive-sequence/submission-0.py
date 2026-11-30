class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        k =set(nums)
        sequence = 0
        for i in k:
            if (i-1) not in  k:
                current = i
                length = 1
                while(current+1) in k:
                    current +=1
                    length +=1
                sequence = max(sequence,length)
        return sequence

        