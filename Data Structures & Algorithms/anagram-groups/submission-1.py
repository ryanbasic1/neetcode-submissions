from typing import List

class Solution: 
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}

        for word in strs:
            ordered = " ".join(sorted(word))
            if ordered in result:
                result[ordered].append(word)
            else:
                result[ordered] = [word]
        # sol  = []
        # for value in result.values():
        #     sol.append(value)
        # return sol
        return [x for x in result.values()]



