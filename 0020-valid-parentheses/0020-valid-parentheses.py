class Solution:
    def isValid(self, s: str) -> bool:
#use (LIFO) queue / stack st every open braket store in stack, every close braket, check if it match with the top braket in stack, if match: remove, otherwize return Flase
        if s == "" or len(s) % 2 != 0: #default rejection when empty or s is odd
            return False
        
        stack = collections.deque()
        #loop thru every char in string 
        for i in range(len(s)):
            #if open braket add to stack
            if s[i] == "(" or s[i] == "{" or s[i] == "[" :
                stack.append(s[i])
            #else when stack not empty, check if current s[i] is a correct match of close braket or not 
            elif len(stack) != 0: 
                if s[i] == ")" and stack.pop() != "(":
                    return False
                elif s[i] == "}" and stack.pop() != "{":
                    return False
                elif s[i] == "]" and stack.pop() != "[":
                    return False
            else: #otherwise, tack is empty at the time we read s[i] and s[i] not an open braket -> invalid parentheses
                return False
        if len(stack) == 0: #check if stack is empty at the end of for-loop
            return True
        else: return False #if stack not empty -> not all open braket has a close -> invalid 
                    
