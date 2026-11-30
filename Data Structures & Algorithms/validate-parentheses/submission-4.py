class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i in "{[(":
                stack.append(i)
            else:
                if len(stack) ==0 :
                    return False
                poped = stack.pop()
                if i == "}" and poped =="{":
                    continue
                if i == "]" and poped =="[":
                    continue
                if i == ")" and poped =="(":
                    continue
                return False
        if len(stack) ==0:
            return True
        else:
            return False
        