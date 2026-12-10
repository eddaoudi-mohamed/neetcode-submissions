class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack  = []
        oper = ['+', '-', '*', '/']

        for ele in tokens : 

            if ele not in oper : 
                stack.append(int(ele))
            else : 
                e2 = stack.pop()
                e1 = stack.pop()
                re = 0
                if ele == "+" : 
                    re = e2+e1
                elif ele == "-":
                    re = e1 - e2
                elif ele == "*" : 
                    re = e2 * e1
                else : 
                    re  = int(e1 / e2)
                stack.append(re)
        return stack.pop()
        