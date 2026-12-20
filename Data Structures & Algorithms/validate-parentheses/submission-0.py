class Solution:
    def isValid(self, s: str) -> bool:
        pairs = { "]" : "[", ")" : "(", "}" : "{"}
        stack_checker = []
        for brackets in s:
            if brackets in pairs:
                if not stack_checker or stack_checker[-1] != pairs[brackets]:
                    return False
                stack_checker.pop()
            else:
                stack_checker.append(brackets)
        return len(stack_checker) == 0

            