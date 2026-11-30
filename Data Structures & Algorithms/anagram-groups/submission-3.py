class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        answer = []
        for i in range(len(strs)):
            key = "".join(sorted(strs[i]))
            if key not in dic:
                dic[key] = [strs[i]]
            else:
                dic[key].append(strs[i])
        return list(dic.values())


        