class Solution:
    def isValid(self, s: str) -> bool:
#use (LIFO) queue / stack st every open braket store in stack, every close braket, check if it match with the top braket in stack, if match: remove, otherwize return Flase
        if s == "" or len(s) % 2 != 0:
            return False
        stack = collections.deque()
        for i in range(len(s)):
            if s[i] == "(" or s[i] == "{" or s[i] == "[" :
                stack.append(s[i])
            elif len(stack) != 0: 
                if s[i] == ")" and stack.pop() != "(":
                    return False
                elif s[i] == "}" and stack.pop() != "{":
                    return False
                elif s[i] == "]" and stack.pop() != "[":
                    return False
            else: 
                return False
        if len(stack) == 0:
            return True
        else: return False
                    
