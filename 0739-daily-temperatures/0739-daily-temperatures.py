class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        #use monotonically decreasing order stack store index of temp
        #day with smallest temp we reach so far(0->i) is top ele in stack
        #every other day_j with higher temp than stack.top and have not find temp
        #higher than day_j is in stack
        stack = collections.deque()
        result = [0] * len(temperatures) #initialize result list by all zeros
        for i in range(len(temperatures)): #loop thru every day in TempList
            while len(stack) != 0 and temperatures[i] > temperatures[stack[-1]]:
            #while stack not empty and we found temperature that greater than smallest value inb stack -> stack[-1], get the day and compute difference of days 
                day_j = stack.pop()
                result[day_j] = i - day_j
            stack.append(i)
            i = i + 1
        
        return result