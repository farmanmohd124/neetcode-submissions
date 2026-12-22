class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "}": "{", "]": "["}

        for st in s:
            if st in "({[":
                stack.append(st)
            else:  # closing bracket
                if not stack:
                    return False
                top_element = stack.pop()
                if pairs[st] != top_element:
                    return False

        return len(stack) == 0