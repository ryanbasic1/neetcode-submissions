# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         cleaned = ''.join(char.lower() for char in s if char.isalnum())
#         if cleaned == s:
#             return True
#         return False
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for i in s:
            if i.isalnum():
                cleaned +=i.lower()
        print(cleaned,len(cleaned))
        low = 0
        high = len(cleaned)-1
        while low < high:
            if cleaned[low] != cleaned[high]:
                return False
            low +=1
            high -=1
        return True

