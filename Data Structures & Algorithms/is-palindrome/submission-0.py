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
        return cleaned == cleaned[::-1]

