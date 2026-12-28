import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        word = re.sub(r"[^a-zA-Z0-9]", "",s).lower()
        for i in range(len(word)):
            if word[i] == word[len(word) - (i+1)]:
                continue
            else:
                return False
                break
        return True
        