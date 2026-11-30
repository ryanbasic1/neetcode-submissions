from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        for i in nums:
            if i in result:
                result[i] +=1
            else:
                result[i] = 1
        sorted_dic = dict(sorted(result.items(), key=lambda x: x[1] ,reverse = True))
        sol = []

        for i in sorted_dic:

            sol.append(i)

            if len(sol) == k:
                break

        return sol



