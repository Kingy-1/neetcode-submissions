import heapq

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
        counter = 0

        find time for each car to get to the end
    
        from the left while the next time is less than or equal to the current time dont update the counter
        
        else if next time is strictly greater than the current time update the counter
        """

        temp = []

        for a, b in zip(position, speed):
            heapq.heappush(temp, (-a, b))
        
        times = []

        while temp:
            pos_speed = heapq.heappop(temp)
            times.append((target+pos_speed[0]) / pos_speed[1])
        
        counter = 1
        slowest = times[0]

        for i in range(1, len(times)):
            if times[i] > slowest:
                slowest = times[i]
                counter += 1

        return counter