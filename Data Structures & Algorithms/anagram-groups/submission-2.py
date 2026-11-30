from typing import List

class Solution: 
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for i  in strs:
            k = "".join(sorted(i))
            if k  in dic:
                dic[k].append(i)
            else:
                dic[k] = [i]
        res  = []
        for i , j in dic.items():
            res.append(j)
        return res
        
       


