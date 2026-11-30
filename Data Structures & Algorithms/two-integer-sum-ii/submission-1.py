class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        seen = {}
        for i,j in enumerate(numbers):
            compliment =  target - j
            if compliment not in  seen:
                seen[j] = i
            else:
                return [seen[compliment]+1,i+1]
      

