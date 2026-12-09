class Solution:
    def isValid(self, s: str) -> bool:
        stack  = []
        opens = ['(','[','{']
        colses = ['}',']',')']
        matches = {
            '(' : ')','[' : ']','{' : '}'
        }
        for  i in range(len(s)) : 
            if(s[i] in opens) : 
                stack.append(s[i])
            else : 
                if len(stack) == 0 : 
                    return False
                cur = stack.pop()
                if matches[cur] != s[i] : 
                    return False
                
        if len(stack) == 0 : 
            return True 
        else  : 
            return False

                