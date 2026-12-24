class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        #key insight is that position is fixed and cars not allow to pass another 
        #and a car faster than the one in front of it will collide into one fleet
        #so by computing the time of each car reach destination will tell us how to   
        #group them, and we only need to count how much fleet

        pair = [[p, s] for p, s in zip(position, speed)]

        #sort pair based on position, and start in reverse order
        pair.sort(reverse=True)
        stack = collections.deque()

        for p, s in pair:
        #start with car closest to destination; 
        #(target - p) / s = time they reach destination
            stack.append((target - p) / s)
            #compare every two car in stack, 
            #if the time_to_Destination for car.far < time_to_Destination for car.closer
            #car.far need less time to destination than car.close, mean they will collide
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop() 
            #after that we don't need to check every car.far with car in stack, because they collide we only keep the car in most front, if they don't collide, seperate fleet will store in the stack, and the car come after will only need to check if they collide with previous fleet.
        return len(stack)
        