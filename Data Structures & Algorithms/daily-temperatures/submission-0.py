class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        stack = []
        
        for i in range(len(temperatures)) : 
             count = 1
             while(stack and temperatures[stack[-1]] < temperatures[i]): 
                 previous_index = stack.pop()
                 result[previous_index] = i - previous_index


             stack.append(i)

        return result
            

            
            