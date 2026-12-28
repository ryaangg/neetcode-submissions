class Solution:
    def isValid(self, s: str) -> bool:
        dict = {"(":")", "{":"}", "[":"]"}
        stack = []
        for char in s:
            if char in dict.keys():
                stack.append(char)
            else:
                if not stack or dict[stack[-1]] != char:
                    return False
                else:
                    stack.pop()

        if stack == []:
            return True
        else:
            return False


        